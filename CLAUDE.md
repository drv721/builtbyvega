# CLAUDE.md: builtbyvega.com build conventions
> Updated 2026-12-09 for the rebuild (Ledger brand in brick). Source of truth for scope and copy: `docs/rebuild-spec.md`. Source of truth for look: `brand/` and `DESIGN.md`.

## What this is
Built by Vega (builtbyvega.com). The site's job: a reputation builder and verifier first, a lead generator second. Proof first, sales second.

## Read first, every session
1. `docs/rebuild-spec.md`: page structure, copy, voice, lead form, SEO. Brand, copy and voice there are locked.
2. `brand/README.md` and `brand/tokens.css`: the final logo, colors and type. Use them as is.
3. `DESIGN.md`: how the brand is applied on the site.
4. `REBUILD.md`: the decision log. Append to it at the end of each session.

## Project structure
```
public/            everything the Worker serves (and nothing else)
  index.html       the whole page: HTML, CSS and JS inline, no build step
  brand/           copies of only the brand files the page uses
src/worker.js      Worker code; runs only for /api/* (the lead form route /api/lead)
migrations/        D1 table definitions (leads)
brand/             master brand files (logo SVG/PNG, tokens.css, font licenses). Do not edit.
docs/              specs. Never served.
wrangler.jsonc     Worker config. Static assets come from ./public
```
Docs (CLAUDE.md, DESIGN.md, REBUILD.md, README.md, docs/, brand/) live at the repo root and are not served. Do not put anything in `public/` that should not be public.

## Brand in one screen (details in DESIGN.md)
- Fonts: Instrument Serif (headings), Instrument Sans (body, buttons), JetBrains Mono (small labels). Syne, EB Garamond and Inter are out.
- Colors: only the variables in `brand/tokens.css`. Never hard-code a hex value in the page.
- Logo: seal lockup in the header, small mark under about 64 px, seal in the footer, favicon set. Light files on light backgrounds, dark files on dark.
- Feel: modern with a heritage look. Generous space, thin rules, cream cards. No gradients, no glows.

## Copy and voice rules
- Write as "we". Avoid "I" wherever possible. Daniel's bio is written about him by name.
- No em dashes anywhere in site copy or docs.
- Never invent results, quotes, numbers, logos or testimonials. Missing words or results get a clearly marked placeholder for Daniel.
- Name V only where the page explains what V is (the services block). Never in the hero, header or footer.
- "Ideas, activated." stays in the hero. "Built by Vega. Run by V." appears only beside V in services.
- Every project link is checked live before it is added or changed.

## Modes
Follow the device setting by default. A toggle overrides it and is saved in the browser. The page links an unchanged copy of tokens.css and switches its dark rule on or off from a small script; color values are never repeated in the page (see DESIGN.md).

## Running locally
Page only:
```bash
python3 -m http.server 8787 --directory public
```
Page plus the lead form (simulated D1 and email, nothing leaves this machine):
```bash
cp .dev.vars.example .dev.vars
npx wrangler d1 migrations apply builtbyvega-leads --local
npx wrangler dev
```
Then open http://127.0.0.1:8787/

## Lead form
`/api/lead` in `src/worker.js`: same-origin check, honeypot field `website`, field checks, Turnstile check, save to D1 (`DB`), email through the `send_email` binding `LEAD_EMAIL` (sender locked to forms@builtbyvega.com). Recipient `LEAD_TO` = dan@builtbyvega.com, set in wrangler.jsonc and locked in the binding. The one secret, `TURNSTILE_SECRET`, lives in Cloudflare, never in the repo (the repo is public). Setup steps: `docs/cloudflare-setup.md`.

## Deployment
Cloudflare Worker `builtbyvega`, static assets from `./public`. Domain builtbyvega.com.
- Workers Builds is connected to this GitHub repo: a push to `main` deploys to production automatically, and a push to any other branch uploads a preview version (not live). So every push is an upload to Cloudflare; push only with Daniel's go.
- Never push to `main`, merge, or deploy without Daniel's explicit go. Deploying is not reversible from his side.
- A preview for review is a version upload, not a deploy, and still needs his go.
- Do not create Cloudflare resources (D1, Turnstile, email routing). List what Daniel needs to set up instead.
- Do not touch `wrangler.jsonc` without stating the deployment impact.

## Conventions
- Single page, mobile first. iPhone Safari is the primary target; every interaction works by touch.
- Respect `prefers-reduced-motion`.
- No new dependencies or external scripts without Daniel's approval. Allowed external: Google Fonts, Cloudflare Turnstile, Cloudflare Web Analytics.
- Any skill or audit that suggests changing colors, fonts, the logo or copy: list it as a note, do not apply it.

## Working style
Preview, then write, then commit, as separate steps. Work in phases and stop for Daniel's review after each. Plain language for Daniel (non-coder): define technical terms, give exact paths and commands. Log locked decisions in REBUILD.md at session close.
