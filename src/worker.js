// builtbyvega.com Worker.
// Static files in ./public are served directly. Only /api/* reaches this code
// (see run_worker_first in wrangler.jsonc).
//
// POST /api/lead
//   1. same-origin and size checks
//   2. honeypot: a filled "website" field is treated as a bot and quietly accepted
//   3. field checks
//   4. Cloudflare Turnstile token check (server side)
//   5. save to D1 (binding DB, table leads)
//   6. email the lead through the send_email binding (LEAD_EMAIL) to env.LEAD_TO
//
// Secret (Worker runtime secret, never committed):
//   TURNSTILE_SECRET  Turnstile secret key
// Plain setting in wrangler.jsonc:
//   LEAD_TO           address that receives leads (dan@builtbyvega.com)

const NEEDS = {
  "customer-experience": "Customer experience",
  brand: "Brand",
  marketing: "Marketing",
  community: "Community project",
  other: "Something else",
  "not-sure": "Not sure yet",
};
const LIMITS = { name: 120, email: 200, business: 160, message: 2000 };
const MAX_BODY_BYTES = 16 * 1024;
const FROM = { email: "forms@builtbyvega.com", name: "builtbyvega.com form" };
const SITEVERIFY = "https://challenges.cloudflare.com/turnstile/v0/siteverify";

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/lead") return handleLead(request, env, ctx);
    if (url.pathname.startsWith("/api/")) return json({ ok: false, error: "not_found" }, 404);
    return env.ASSETS.fetch(request);
  },
};

async function handleLead(request, env, ctx) {
  if (request.method !== "POST") {
    return json({ ok: false, error: "method_not_allowed" }, 405, { Allow: "POST" });
  }

  // Same-origin only: browsers always send Origin on a POST fetch.
  const origin = request.headers.get("Origin");
  if (!origin || origin !== new URL(request.url).origin) {
    return json({ ok: false, error: "bad_origin" }, 403);
  }

  const length = Number(request.headers.get("Content-Length") || 0);
  if (length > MAX_BODY_BYTES) return json({ ok: false, error: "too_large" }, 413);

  let form;
  try {
    form = await request.formData();
  } catch {
    return json({ ok: false, error: "bad_request" }, 400);
  }

  // Honeypot. Real people never see this field. Pretend success so bots learn nothing.
  if (str(form.get("website"))) return json({ ok: true });

  const lead = {
    name: clean(form.get("name"), LIMITS.name),
    email: clean(form.get("email"), LIMITS.email).toLowerCase(),
    business: clean(form.get("business"), LIMITS.business),
    need: str(form.get("need")),
    message: str(form.get("message")).trim().slice(0, LIMITS.message),
    country: request.cf && request.cf.country ? String(request.cf.country) : null,
  };

  const fields = [];
  if (!lead.name) fields.push("name");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(lead.email)) fields.push("email");
  if (!Object.hasOwn(NEEDS, lead.need)) fields.push("need");
  if (!lead.message) fields.push("message");
  if (fields.length) return json({ ok: false, error: "invalid", fields }, 400);

  const token = str(form.get("cf-turnstile-response"));
  if (!token) return json({ ok: false, error: "challenge_missing" }, 400);
  const check = await verifyTurnstile(token, request.headers.get("CF-Connecting-IP"), env);
  if (!check.success) {
    console.warn("turnstile_failed", check["error-codes"]);
    return json({ ok: false, error: "challenge_failed" }, 403);
  }

  // Save first, so a lead is never lost if email fails.
  let id = null;
  try {
    const row = await env.DB.prepare(
      "INSERT INTO leads (name, email, business, need, message, country) VALUES (?, ?, ?, ?, ?, ?) RETURNING id"
    )
      .bind(lead.name, lead.email, lead.business || null, lead.need, lead.message, lead.country)
      .first();
    id = row ? row.id : null;
  } catch (e) {
    console.error("d1_insert_failed", e && e.message);
  }

  let emailError = null;
  try {
    await env.LEAD_EMAIL.send(buildEmail(lead, env.LEAD_TO, id));
  } catch (e) {
    emailError = (e && (e.code || e.message)) || "unknown";
    console.error("email_failed", emailError);
  }

  if (id !== null) {
    ctx.waitUntil(
      env.DB.prepare("UPDATE leads SET email_status = ?, email_error = ? WHERE id = ?")
        .bind(emailError ? "failed" : "sent", emailError ? String(emailError).slice(0, 200) : null, id)
        .run()
        .catch((e) => console.error("d1_update_failed", e && e.message))
    );
  }

  // Success if the lead reached at least one place.
  if (id === null && emailError) return json({ ok: false, error: "server_error" }, 500);
  return json({ ok: true });
}

async function verifyTurnstile(token, ip, env) {
  if (!env.TURNSTILE_SECRET) return { success: false, "error-codes": ["missing-secret"] };
  const body = { secret: env.TURNSTILE_SECRET, response: token, idempotency_key: crypto.randomUUID() };
  if (ip) body.remoteip = ip;
  try {
    // TURNSTILE_VERIFY_URL exists only for local testing (.dev.vars). Production uses SITEVERIFY.
    const res = await fetch(env.TURNSTILE_VERIFY_URL || SITEVERIFY, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    return await res.json();
  } catch (e) {
    return { success: false, "error-codes": ["internal-error"] };
  }
}

function buildEmail(lead, to, id) {
  const need = NEEDS[lead.need];
  const rows = [
    ["Name", lead.name],
    ["Email", lead.email],
    ["Business", lead.business || "(not given)"],
    ["Needs", need],
    ["Country", lead.country || "(unknown)"],
    ["Lead #", id === null ? "(not saved to database)" : String(id)],
  ];
  const text =
    rows.map(([k, v]) => `${k}: ${v}`).join("\n") +
    `\n\nMessage:\n${lead.message}\n\nReply to this email to answer ${lead.name} directly.\n`;
  const html =
    `<table cellpadding="4" style="font-family:Arial,sans-serif;font-size:14px">` +
    rows.map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td>${esc(v)}</td></tr>`).join("") +
    `</table><p style="font-family:Arial,sans-serif;font-size:14px;white-space:pre-wrap">${esc(lead.message)}</p>` +
    `<p style="font-family:Arial,sans-serif;font-size:12px;color:#666">Reply to this email to answer ${esc(lead.name)} directly.</p>`;
  return {
    to,
    from: FROM,
    replyTo: { email: lead.email, name: lead.name },
    subject: `New lead: ${lead.name} (${need})`.slice(0, 200),
    text,
    html,
  };
}

function str(v) {
  return typeof v === "string" ? v : "";
}
// Single-line field: trim, drop control characters and line breaks, cap length.
function clean(v, max) {
  return str(v).replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, max);
}
function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}
function json(data, status = 200, headers = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...headers },
  });
}
