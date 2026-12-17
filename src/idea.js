// /api/idea: the "What's your idea?" closer on /southside-drops.
// It sends one short request to the Claude API and returns a first take.
//
// It stays OFF until both of these exist in Cloudflare (Workers > builtbyvega > Settings > Variables and Secrets):
//   ANTHROPIC_API_KEY  secret: the Claude API key (never committed)
//   IDEA_DAILY_LIMIT   secret: the most first takes per day (UTC), for example 50. The hard spend cap.
// While either is missing, GET /api/idea answers {on:false} and the page shows only the lead form.
//
// Spend cap: every request is capped at MAX_TOKENS output tokens, and the D1 table idea_usage
// (migrations/0002_idea_usage.sql) counts requests per day, refusing any over IDEA_DAILY_LIMIT.
// Set a monthly spend limit on the API key's workspace in the Claude Console as a second cap.
//
// POST /api/idea: same-origin and size checks, honeypot, idea length, Turnstile, daily cap, Claude API.

import { verifyTurnstile, json, str } from "./shared.js";

const API_URL = "https://api.anthropic.com/v1/messages";
const API_VERSION = "2026-10-21";
const MODEL = "claude-haiku-5-5"; // fast tier
const MAX_TOKENS = 1200; // thinking and the reply share this ceiling
const MAX_BODY_BYTES = 8 * 1024;
const IDEA_MIN = 12;
const IDEA_MAX = 1000;

const SYSTEM = `You write a first take on a small-business or community idea for Built by Vega, a studio in Chicago and New York City. Write as "we", warm and plain, like a person talking, for a non-technical reader. No em dashes. No headings, no lists, no bold.

How we think:
Start at the community level. A brand works when the people it serves would be proud to be part of it.
Real people are the story: the founder, the coaches, the customers. Their faces and voices beat any slogan.
Everybody brings something to the table. Look for partners who already have the audience, like a league, a school, a local business or a cause.
Show up where people already gather, and keep showing up until it becomes a ritual.
Earn attention before buying it. Word of mouth, referrals and community come before paid ads.
Be honest. We've read one or two sentences, so we plant seeds we can drop if they don't work in real life.

In 90 to 140 words, say who the idea is really for and what story would make them proud to be part of it. Then plant a seed: say we'd explore ideas, events, experiences, activations or partnerships, with one or two examples that fit. Never suggest a name. Never promise a first move or a result. Mention operations only if they decide whether the brand can work. Never invent facts, prices, results or statistics. If the idea is unclear, say what we'd ask first. If the message is not an idea (abuse, spam, a request for something unrelated), reply only: We'd love to hear an idea. Tell us the one you keep coming back to.

Examples. Match their thinking, not their wording.

Idea: A taco truck at Little League games.
Take: The best part of this idea is where it shows up: right next to the bleachers, part of a family's Saturday. The story that would make people care is the one behind the truck. Whose recipes are these, and what's their tie to the neighborhood or the game? A business that backs the kids is easy for parents to root for, so we'd treat the league as a partner, not just a parking spot. We'd explore ideas like sponsoring a team, giving part of a game day's sales back to the league, or being the truck families look for on opening day. If the league runs its own concession stand, we'd want to work with it, not against it. Tell us more about who's behind the truck.

Idea: Hitting clinics for kids in Pilsen.
Take: This has a story people will root for: neighborhood players handing the game down to Pilsen kids. That story is the brand, so the coaches' faces and voices should lead, not the schedule. The families it's for want a place their kids belong, which points toward something that feels like a club, with a look kids would be proud to wear. We'd explore ideas like short videos of a coach working with one kid, shared through local schools and community groups, or an end-of-season game where families fill the stands. A story like this could also open doors with local businesses who want to be part of it.

Idea: An app for sneaker collectors.
Take: Sneaker people already have a strong identity, so the brand question comes first: which collector is this for? A brand for the hype-release chaser feels very different from one for the person who wears and restores vintage pairs. Before we could say much about the look or the voice, we'd want to know who you picture opening it every day and what they'd feel that other apps miss. Once that's clear, we'd explore ideas like building the launch around a small group of collectors who embody that person, or a meetup where people bring their best pairs. Tell us who you see, and we can take it from there.`;

export function ideaIsOn(env) {
  return Boolean(env.ANTHROPIC_API_KEY) && Number(env.IDEA_DAILY_LIMIT) > 0;
}

export async function handleIdea(request, env) {
  if (request.method === "GET") return json({ on: ideaIsOn(env) });
  if (request.method !== "POST") return json({ ok: false, error: "method_not_allowed" }, 405, { Allow: "GET, POST" });

  const origin = request.headers.get("Origin");
  if (!origin || origin !== new URL(request.url).origin) return json({ ok: false, error: "bad_origin" }, 403);
  if (!ideaIsOn(env)) return json({ ok: false, error: "off" }, 503);

  const length = Number(request.headers.get("Content-Length") || 0);
  if (length > MAX_BODY_BYTES) return json({ ok: false, error: "too_large" }, 413);

  let form;
  try {
    form = await request.formData();
  } catch {
    return json({ ok: false, error: "bad_request" }, 400);
  }
  if (str(form.get("website"))) return json({ ok: false, error: "off" }, 503);

  const idea = str(form.get("message")).trim();
  if (idea.length < IDEA_MIN || idea.length > IDEA_MAX) return json({ ok: false, error: "invalid", fields: ["message"] }, 400);

  const token = str(form.get("cf-turnstile-response"));
  if (!token) return json({ ok: false, error: "challenge_missing" }, 400);
  const check = await verifyTurnstile(token, request.headers.get("CF-Connecting-IP"), env);
  if (!check.success) return json({ ok: false, error: "challenge_failed" }, 403);

  // Daily cap. Counted before the call, so a burst can never pass the limit.
  const day = new Date().toISOString().slice(0, 10);
  let calls;
  try {
    const row = await env.DB.prepare(
      "INSERT INTO idea_usage (day, calls) VALUES (?, 1) ON CONFLICT(day) DO UPDATE SET calls = calls + 1 RETURNING calls"
    ).bind(day).first();
    calls = row ? row.calls : Infinity;
  } catch (e) {
    console.error("idea_usage_failed", e && e.message);
    return json({ ok: false, error: "off" }, 503);
  }
  if (calls > Number(env.IDEA_DAILY_LIMIT)) return json({ ok: false, error: "limit" }, 429);

  let res;
  try {
    res = await fetch(API_URL, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        "x-api-key": env.ANTHROPIC_API_KEY,
        "anthropic-version": API_VERSION,
      },
      body: JSON.stringify({
        model: MODEL,
        max_tokens: MAX_TOKENS,
        output_config: { effort: "low" },
        system: SYSTEM,
        messages: [{ role: "user", content: idea }],
      }),
    });
  } catch (e) {
    console.error("idea_fetch_failed", e && e.message);
    return json({ ok: false, error: "ai_failed" }, 502);
  }
  if (!res.ok) {
    console.error("idea_api_status", res.status);
    return json({ ok: false, error: "ai_failed" }, 502);
  }
  const data = await res.json().catch(() => null);
  if (!data || data.stop_reason === "refusal") return json({ ok: false, error: "ai_failed" }, 502);
  const take = (data.content || [])
    .filter((b) => b && b.type === "text")
    .map((b) => b.text)
    .join("\n")
    .replace(/\u2014/g, ", ")
    .trim();
  if (!take) return json({ ok: false, error: "ai_failed" }, 502);
  return json({ ok: true, take });
}
