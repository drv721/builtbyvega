# builtbyvega.com rebuild spec

> Copy of the Claude Doc "builtbyvega.com rebuild spec", revision 19, taken Dec 9, 2026. Two changes from the doc: the brand files now live in `brand/` at the repo root (the doc pointed to a project folder outside the repo), and one case-study candidate that isn't cleared for public mention is left out.

Dec 8, 2026 · For Claude Code, from the drv721/builtbyvega repo

## Goal

The site's job, in Daniel's words: "a reputation builder / verifier and as a lead gen for business should I market it." Proof first, sales second. Almost no one has seen the current site, so nothing on it needs to carry over for continuity.

## What the repo is today (checked Dec 8)

- **Stack:** one hand-built index.html (inline CSS and JS, Google Fonts only), served as static assets by a Cloudflare Worker named builtbyvega. Last push Aug 10, 2026 (v15). No build step.
- **Live:** builtbyvega.com serves that page, with a "Notify me" box that saves nothing and the address hello@builtbyvega.com.
- **Problem:** wrangler.jsonc serves the whole repo root, so README.md and the other docs are public (builtbyvega.com/README.md loads).
- **Keep:** the Worker and domain, single-file approach, mobile first (iPhone Safari), reduced-motion support, the "real data only" rule, "deploy needs Daniel's go".
- **Replace:** the navy and orange palette, EB Garamond and Inter, the CSS split V, wave divider, flip cards, the hour-based theme switch, the notify box, and the brand rules in CLAUDE.md and DESIGN.md, which now describe the old brand and would steer a build the wrong way.

## Page structure (one page, in this order)

1. **Header:** lockup logo (light or dark file to match the mode), links About, Services, Work, Contact (order changed by Daniel Dec 9, 2026, to match the page), a mode toggle.
2. **Hero:** "Ideas, activated." with this line directly under it, word for word: "We build and run your brand, marketing and customer experience." (changed by Daniel Dec 9, 2026; was "We handle the work your business can't skip, so you can focus on what you do best.") Main button "Start a project" (to the form), second link "See the work".
3. **Founder:** Daniel's path from running partnerships and sponsorships at Metro to building real products with AI, plus Chicago and New York roots. Short, written about Daniel by name rather than in first person, with a photo if he has one. Daniel writes or approves every line.
4. **Services:** three short blocks, no prices at launch (recommendation). V goes first as one offer that combines an AI front desk for clients and a marketing engine, built fully before it is sold, with the line "Built by Vega. Run by V." beside it; then website and brand builds; then marketing and partnership strategy.
5. **Work:** three or four case studies. Each card: the problem, what he built, the result, tools used, a live link. Results are only real ones Daniel supplies; no invented numbers, quotes or logos. Build this section last, since none of the candidate projects is fully finished yet; until then it holds placeholder cards.
6. **Contact:** the lead form (below) and a plain email link to the same address that gets leads (not hello@builtbyvega.com).
7. **Footer:** seal mark, "NEW YORK CITY · CHICAGO", email, year.

## Design rules (from the brand folder)

- **Files:** `brand/` at the repo root holds tokens.css, every logo SVG and PNG, the favicons and the font licenses. Use tokens.css as is.
- **Colors:** light uses oat #F1EADF, cream cards #FAF6EF, espresso text #2B211C, brick #973421 for buttons and links, periwinkle #4F58B0 for labels. Dark uses page #111A2B, cards #34476A, brick #E48A6E, periwinkle #A9B0F2. Every text pair in tokens.css already passes 4.5:1.
- **Type:** Instrument Serif for headings, Instrument Sans for body and buttons, JetBrains Mono for small labels. Syne is out everywhere.
- **Logo:** seal lockup in the header, solid stamp as the alternate, small mark under about 64 px, favicon.svg plus the 32, 180 and 512 PNGs.
- **Modes:** follow the device setting by default, with a toggle saved in the browser (recommendation). tokens.css only has the device-setting rule, so the toggle needs a class override.
- **Feel:** modern with a heritage look. Generous space, thin rules, cream cards, no gradients or glows.
- **Voice:** write as "we", which reads as a larger business with more resources, and avoid "I" wherever possible. Name V only where the page explains what V is, such as the services block. Never use V in the hero or anywhere a visitor would ask "who's V?".

## Lead form

- **Fields:** name, email, business, what they need (AI front desk, website, brand, marketing, something else), short message. Spam guard: Cloudflare Turnstile plus a hidden honeypot field.
- **Delivery (recommendation):** add a small Worker route /api/lead that checks the Turnstile token, saves the lead to a D1 database, and emails Daniel's builtbyvega address (believed to be dan@builtbyvega.com; it forwards to another inbox) through a send_email binding locked to that one destination_address. Cloudflare's docs say free-plan sends go only to verified addresses, which fits, and the sender must be on an onboarded domain, so builtbyvega.com needs email set up first. Before building, confirm the exact address and how its forward is set up, and test whether the binding accepts it or needs the verified inbox it forwards to.
- **After sending:** a thank-you message on the page, nothing else.

## SEO basics

Title and meta description, canonical URL, Open Graph image made from the lockup, the favicon set, Person and Organization structured data, robots.txt and sitemap.xml, one h1, alt text on every image, Cloudflare Web Analytics (the repo's August decision log says "deliberate + transparent").

## Build checklist for Claude Code

1. Work on a branch. Never deploy or push to main without Daniel's go.
2. Move the site into a public/ folder and point assets there, so the docs stop being served.
3. Rewrite CLAUDE.md and DESIGN.md for the new brand; log the change in REBUILD.md.
4. Copy the brand files from `brand/` into public/brand/ (only the files the site uses).
5. Build the sections above, case studies last, with placeholder slots wherever Daniel's words or results are still missing.
6. Build /api/lead, D1 table and Turnstile; test a real submission end to end.
7. Check both modes, iPhone Safari, reduced motion and contrast.
8. Upload a preview version for Daniel; deploy only after his yes.

## Decisions and open questions

- **Case studies:** built last, since none of the candidate projects is fully finished yet. Candidates: the Laney Belle library app, Mets360 charts and Instagram carousel, and the three on today's site (Southside Drops, R.E.D., My Plan). Picks still open.
- **V:** the service block names both the AI front desk and the marketing engine, as one offer.
- **Positioning line:** "We build and run your brand, marketing and customer experience." (changed by Daniel Dec 9, 2026). It sits directly under "Ideas, activated." in the hero.
- **Leads:** go to Daniel's builtbyvega address, which forwards to another inbox. Open: confirm the exact address (believed to be dan@builtbyvega.com).
- **Taglines:** "Ideas, activated." stays in the hero. "Built by Vega. Run by V." stays only in the services block next to V, never in the header or footer.
