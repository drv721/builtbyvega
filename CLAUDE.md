# CLAUDE.md: builtbyvega.com build conventions
> Updated 2026-12-11: the rebuild is live on builtbyvega.com since Dec 10 (main = production). Since Dec 11 the live site is the one-screen layout with panel cards, in Sumi & Shu (three colors, light only) with one type scale. Source of truth for scope and copy: `docs/rebuild-spec.md`. Source of truth for look: `brand/`, `DESIGN.md` and the brand book `docs/brand-book.html`.

## What this is
Built by Vega (builtbyvega.com). The site's job: a reputation builder and verifier first, a lead generator second. Proof first, sales second.

## Read first, every session
1. `docs/rebuild-spec.md`: page structure, copy, voice, lead form, SEO. Brand, copy and voice there are locked.
2. `brand/README.md` and `brand/tokens.css`: the final logo, colors and type. Use them as is.
3. `DESIGN.md`: how the brand is applied on the site. The brand book (`docs/brand-book.html`, words in `docs/brand-book.md`) is the full reference; it is also a private Claude artifact Daniel can share.
4. `REBUILD.md`: the decision log. Append to it at the end of each session.

## Project structure
```
public/            everything the Worker serves (and nothing else)
  index.html       the whole page: HTML, CSS and JS inline, no build step
  sample-dashboard.html  the read-only sample client dashboard, served at /sample-dashboard (noindex)
  index.md         the home page's words as Markdown, for AI tools (keep in step with index.html)
  llms.txt         short summary and links for AI tools (keep in step with index.html)
  og.png           social share image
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
- Colors: Sumi & Shu, light only: paper #FEFCF8, sumi ink #1C1B1A, Shu vermilion #B03A1F, plus four fixed mixes of sumi into paper. Only the variables in `brand/tokens.css`. Never hard-code a hex value in the page. No dark mode, no toggle; pages declare `color-scheme: only light`.
- Type: every "V" is upright Instrument Serif, even inside sans text.
- Place order: Chicago first, then New York City, everywhere. The place line matches the lockup's line (Instrument Sans 600, wide tracking, accent).
- Logo: the `*-light-aishu` files, on paper only. Seal lockup in the header (its seal turns as the coin), small mark under about 64 px, seal in the footer, solid Shu stamp as the coin's face and thank-you stamp. Tab icon: the small mark with a paper fill; iPhone home screen: the full seal on paper (Daniel, Dec 11).
- Type: one size per kind of text (`--t-*` variables at the end of the page's stylesheet); don't add new sizes.
- Feel: modern with a heritage look, a printed program on warm paper. Thin rules, numbered sections, outlined cards with no fill, square corners. No gradients, no glows, no shadows.
- Layout: the landing fits one screen; sections open as panel cards (native `<dialog>`) from a row of four tiles. Every card must fit one screen with no scroll on desktop (check 1280x720, 1440x800, 1920x1080).

## Copy and voice rules
- Write as "we". Avoid "I" wherever possible. Daniel's bio is written about him by name.
- No em dashes anywhere in site copy or docs.
- Never invent results, quotes, numbers, logos or testimonials. Missing words or results get a clearly marked placeholder for Daniel.
- Name V only where the page explains what V is (the What We Do block). Never in the hero, header or footer.
- "Ideas, activated." stays in the hero. "Built by Vega. Run by V." appears only beside V in services.
- Every project link is checked live before it is added or changed.
- Any copy change in `index.html` is made in `index.md` (and `llms.txt` if it touches the summary) in the same commit. Never show AI tools content that people cannot see.

## Theme
Sumi & Shu, light only, since Dec 11, 2026 (it replaced the Dec 9 blue theme). No dark mode, no device-based switch, no toggle. Both pages link an unchanged copy of tokens.css (`public/brand/tokens.css`); color values are never repeated in a page (see DESIGN.md).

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
`/api/lead` in `src/worker.js`: same-origin check, honeypot field `website`, field checks (need is one of customer-experience, brand, marketing, community, other, not-sure), Turnstile check, save to D1 (`DB`), email through the `send_email` binding `LEAD_EMAIL` (sender locked to forms@builtbyvega.com). Recipient `LEAD_TO` = dan@builtbyvega.com, set in wrangler.jsonc and locked in the binding. The one secret, `TURNSTILE_SECRET`, lives in Cloudflare, never in the repo (the repo is public). A Cloudflare rate limiting rule ("Lead form rate limit") blocks more than 5 requests in 10 s per IP to `/api/lead`. Setup steps: `docs/cloudflare-setup.md`.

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
