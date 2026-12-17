// Helpers shared by the /api/lead and /api/idea routes.

const SITEVERIFY = "https://challenges.cloudflare.com/turnstile/v0/siteverify";

export async function verifyTurnstile(token, ip, env) {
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

export function str(v) {
  return typeof v === "string" ? v : "";
}

export function json(data, status = 200, headers = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...headers },
  });
}
