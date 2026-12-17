# BbV Website: REBUILD log

> G1: state lives in files, not threads. This log is the locked-decision record for the builtbyvega.com build. Sessions die; this file doesn't.
> Repo: `drv721/builtbyvega` (clone used in build sessions: `~/OpenWorker/<workspace>/bbv-repo`)

## Budget envelope (G6)
Smallest shippable slice: stage-1 landing, single-file, deployable. Soft budget: one focused build session (no metering).

## Locked decisions (append only)

### 2026-08-06 (walkthrough: bbv_decisions_log.md, full record in Vega/Deliverables/BbV-Design/)
- Taglines: leading = "Ideas, activated." · brand line = "Built by Vega. Run by V." (run, singular)
- Type: EB Garamond 600 headline · Instrument Serif italic promise (set LARGER) · Inter body · JetBrains Mono accents
- "What's Your Idea?" centerpiece = stage 2 (needs V backend). Stage 1 ships without it.
- Logo: NOT final: text lockup + OpenDesign iterations
- Sequencing: no piecemeal deploys. Step 1 = landing w/ interactive element ASAP; Step 2 = full 6-section site at once
- Services: full T1/T2/T3 tiers (Strategy Sprint → Campaign Execution → V Deployment) in stage 2
- Domain: builtbyvega.com (live). Analytics: Cloudflare, deliberate + transparent

### 2026-08-07 (design brief v3 + step1 landings v4–v8, then OpenDesign round-3 prep)
- Color: **ORIGINAL navy #002D72 + orange #FF5910** won (over verdigris/harvest-java/slate explorations). Off-white #FAFAF7 12-col grid bg kept. Optional mint tertiary in stage 2.
- Hero that LANDED: centered "Ideas, activated." (not oversized) → two flip-path cards below (solid-color faces, no /01 /02 markers) → summary subhead, "That's where we come in." italic + orange
- Final card copy locked (see bbv_landing_design_brief_v3.html)
- Approved landing built: bbv_landing-step1 (navy + palette)

### 2026-08-10 (this session: v13 complete build)
- **Picked up from v12-standalone.html** (Desktop, the other chat's latest): full single page (hero, two-path flip cards, capabilities, about, contact). Adopted it as the base.
- **Built v13 (bbv_landing-v13-complete.html):**
  - Added **Work section** (#work): Southside Drops, R.E.D. (red.builtbyvega.com), My Plan, "Your next thing"; every link VERIFIED live 2026-08-10 (curl 200/301)
  - Renamed capabilities → **Services** with the T1/T2/T3 tiers (Strategy Sprint / Campaign Execution / V Deployment)
  - Fixed About copy: "Daniel Vega, with V at the controls" (was "one AI partner", read oddly)
  - Added email link `hello@builtbyvega.com`, nav anchor chips, reduced-motion support, meta description
  - Kept: light/dark theme system, split-V, wave divider, flip cards, notify-me
- **Repo rebuilt:** index.html = v13 (replaced 1.7MB stale React bundle), DESIGN.md + README + CLAUDE.md updated to reality.
- **Deploy: NOT DONE: awaiting Daniel's explicit go** (irreversible bucket rule). Command: `npx wrangler deploy` from bbv-repo.

### 2026-08-10 (iteration 2: v14, Daniel's direct feedback)
- **V split mark colors now follow the headline + tagline** in both themes: `--split-a:var(--ink)` (headline), `--split-b:var(--accent)` (tagline); no more navy/ember in the V.
- **Wave divider = accent orange (`var(--accent)`) in light, ice (`#D2E8E3`) in dark.**
- **Section order changed** (was: Two paths → Work → Services → About): now **Hero → The work → The studio → What we build → Choose your path → Contact**.
- Nav chips relabeled to match (WORK / THE STUDIO / WHAT WE BUILD / CONTACT); section indexes renumbered / 02–/ 05.
- Built via `build_v14.py` script from v13 source. File: `bbv_landing-v14.html` → synced to repo `index.html`.
### 2026-08-10 (iteration 3: v15, Daniel's direct feedback)
- **The studio moved ABOVE the work**: new order: **Hero → The studio → The work → What we build → Choose your path → Contact**. Indexes renumbered (/ 02 = The studio, / 03 = The work); nav chips flipped to THE STUDIO / WORK / WHAT WE BUILD / CONTACT.
- **"activated" in the leading tagline is now underlined** with the logo-creation treatment: `.underline-mark`: a 4px accent line at 92% under the word (`background-image` method, matching the step1 landing variants).
- **The sputnik white box is filled**: the `visual-card` in The studio (previously just the V-star SVG alone) now carries a status stack: “V active” (pulsing dot), and the line “Daniel runs the studio. V runs the tools.”; real content, no fabricated stats.
- **The V split now sits exactly at the stroke seam**: gradient changed from `100deg` → `72deg` (diagonal following the right stroke's inner edge), stops `50.5% / 49.5%`. Verified by pixel-map: left stroke fully ink, right stroke FULLY accent orange, apex cut clean; no orange creep onto the left arm.
- **Wave mark now has color variants** (accent / verdigris / ice), driven by a `--wave` token (light + dark each). The three looks render as separate files so Daniel can pick:
  - `bbv_landing-v15.html` (default) + `bbv_landing-v15-wave-accent.html`: light = accent orange, dark = ice
  - `bbv_landing-v15-wave-verdigris.html`: verdigris `#2F6F6A` in both themes
  - `bbv_landing-v15-wave-ice.html`: ice `#D2E8E3` in both themes
- Built via `build_v15.py` from v14 source. Files: `bbv_landing-v15*.html` → synced to repo `index.html` (base v15).


## Verification state (2026-08-10, v15)
- Local preview served at `http://127.0.0.1:8787/bbv_landing-v15.html` (base) + `bbv_landing-v15-wave-{accent,verdigris,ice}.html` (wave looks); repo copy at `/bbv-repo/index.html`
- Headless render: order ABOUT→WORK→SERVICES→TWO PATHS in DOM (studio above work), indexes / 02–/ 05, themes apply (light + dark screenshots on Desktop: bbv-v15-*.png, incl. per-wave variants)
- V fold pixel-verified: left stroke ink, right stroke fully orange, clean seam at apex (72deg)
- Wave variants render distinct (checksums differ per color, light AND dark)
- Live links verified: murakami (301→/), red.builtbyvega.com (200), meals.html (200), red-api feed (200 JSON), builtbyvega.com (200)

## Open items
- [ ] Daniel reviews v15 (Desktop previews + localhost): pick wave color (accent / verdigris / ice) → anything to change
- [ ] Deploy to Cloudflare Workers (needs token + Daniel's go)
- [ ] Stage 2: "What's Your Idea?" V-backend centerpiece, logo via OpenDesign, contact form backend, real case-study depth
---

### 2026-12-09 (rebuild, phase 1: repo cleanup)
- **New brand replaces the August direction.** Ledger in brick with periwinkle (chosen Dec 8, 2026; logo v2 chosen Dec 9). Master files in `brand/`, spec in `docs/rebuild-spec.md`. Everything above this entry about navy/orange, EB Garamond, Inter, the split V, wave divider, flip cards, hour-based theme and notify box is superseded.
- **Branch:** `rebuild`, cut from `brand-assets`. Nothing goes to `main`, nothing is merged or deployed without Daniel's go.
- **Site moved into `public/`.** `index.html` now lives at `public/index.html` (still the old v15 page until phase 2 replaces it).
- **`wrangler.jsonc` assets directory changed from `.` to `./public`.** Deployment impact: on the next deploy, README.md, CLAUDE.md, DESIGN.md, REBUILD.md, docs/ and brand/ stop being served (builtbyvega.com/README.md currently loads). The page itself is unaffected. Nothing deployed.
- **CLAUDE.md and DESIGN.md rewritten** for the new brand, the spec's page structure and voice rules. README.md updated to match.
- **Mode toggle decision:** device setting on first visit, choice saved as `localStorage` `bbv_mode` (approved by Daniel). Revised in phase 2 so color values are never repeated (see below).

### 2026-12-09 (rebuild, phase 2: sections)
- **Daniel's notes applied:** `bbv_mode` approved with first visit following the device; tokens.css is copied unchanged to `public/brand/` and linked, so `brand/` stays the one source (no color values repeated in the page); small labels in JetBrains Mono per the spec; JetBrains Mono OFL license added as `brand/OFL-JetBrainsMono.txt`.
- **How the toggle works without repeating tokens:** an inline script after the tokens link switches the media condition of the tokens' dark rule (`all` / `not all` / original). Tested in Chromium: both device modes, toggle, saved choice survives reload, logo swaps. Not yet tested in Safari (no WebKit in this environment).
- **Page built in spec order:** header (lockup, Work, Services, About, Contact, toggle), hero (locked copy, "Start a project", "See the work"), founder, work (three placeholder cards), services (V first with "Built by Vega. Run by V."), contact (form fields, honeypot, email link), footer (mark, NEW YORK CITY · CHICAGO, email, year).
- **Brand files in public/brand/:** tokens.css, lockup light/dark, mark light/dark, favicon.svg, favicon 32/180/512 PNG.
- **SEO basics:** title, description, canonical, Open Graph and Twitter tags, `og.png` (1200 x 630, rendered from the light lockup on oat), favicon set, Organization and Person structured data, robots.txt, sitemap.xml. Cloudflare Web Analytics not added yet (needs Daniel's site token or the dashboard's automatic setup).
- **Placeholders, all marked `class="tbd"` in the page:** founder photo, founder bio draft, case studies, services copy draft, lead address. Every `tbd` must be gone before launch.
- **Form:** checks fields in the browser only; sending is wired in phase 3.

### 2026-12-09 (rebuild, phase 3: lead form)
- **Lead address confirmed by Daniel:** dan@builtbyvega.com, forwarded to his Gmail by Email Routing. "To confirm" tag removed.
- **Account checked (read only):** Email Routing on; one verified destination (Gmail); account email sending is "verified only", so the send_email binding can reach the Gmail but not dan@builtbyvega.com until builtbyvega.com is onboarded for Email Sending (Workers Paid, beta). No D1 or Turnstile yet.
- **Recipient kept out of the repo:** the repo is public, so the recipient is the Worker secret `LEAD_TO`, not a `destination_address` in wrangler.jsonc. Binding locked to sender forms@builtbyvega.com.
- **Built:** `src/worker.js` (/api/lead: origin check, honeypot, field checks, Turnstile siteverify, D1 insert, email with reply-to set to the visitor, status written back to D1), `migrations/0001_leads.sql` (no IP stored, country only), form wiring in the page (Turnstile loads only when the form is near, follows the mode, thank-you on success, reset on failure).
- **`wrangler.jsonc` changed:** added `main`, assets binding with `run_worker_first: ["/api/*"]`, D1 binding (ID placeholder), send_email binding. Deployment impact: once deployed, /api/* runs Worker code; every other path is still served straight from ./public. Not deployed.
- **Tested locally (wrangler dev, simulated D1 and email):** all rejection paths, success path, header-injection attempt neutralised, HTML escaped in email, browser flow in both modes. challenges.cloudflare.com is blocked in this build environment, so Turnstile was stood in by a local fake; the real widget gets tested on the first preview.
- **Daniel's setup list:** `docs/cloudflare-setup.md`.

### 2026-12-09 (Daniel's copy review)
- **Hero line changed by Daniel:** "We build and run your brand, marketing and customer experience." replaces "We handle the work your business can't skip, so you can focus on what you do best." (read as word soup: abstract phrases, nothing a visitor could check). Updated in the page, meta and Open Graph descriptions, DESIGN.md and the spec.
- **Services unchanged:** Daniel says what he sells fits under brand, marketing and customer experience, so the three service blocks and form options stay as built.
- **Setup done:** Turnstile widget created (site key in the page), D1 `builtbyvega-leads` created by Daniel, `leads` table created with his go, lead recipient locked to dan@builtbyvega.com (now a Google Workspace inbox, verified as an Email Routing destination). Preview built from the branch: https://rebuild-builtbyvega.vegajunkmail.workers.dev. Live site unchanged.

### 2026-12-09 (Daniel's layout review)
- **Order changed by Daniel:** menu and page are now About, Services, Work, Contact (was About, Work, Services on the page and Work, Services, About in the menu). Spec and DESIGN.md updated.
- **Header logo 40% larger:** 67px tall on phones, 90px on desktop (was 48 to 64px). Below 360px wide it is 58px so the mode toggle stays on the same row.

### 2026-12-09 (signature details)
- **Approved by Daniel, built:** live NYC and Chicago clocks in a strip above the header (top only; the footer line is locked copy), a "What's your idea?" box in the hero that hands off to the form, the solid seal stamped onto the hero on load and onto the thank-you card, "Start with this" links on each service card that preselect the need, a compact bar with the current section underlined, and drafting-style dimension lines in place of plain dividers.
- **Calls for Daniel to confirm:** the idea box placeholder "A few words is plenty" is new copy; the button keeps the locked label "Start a project". The stamp sits above the headline on phones (it covered "activated." when placed beside it).
- **Reloads start at the top (Daniel saw the page open on About):** in-page links no longer leave #section in the address bar, and the browser no longer restores the old scroll spot on reload. Shared links like /#contact still open on that section.
- **Checked:** both modes at 320, 375, 390, 430, 768, 960 and 1280 px with no sideways scroll, idea and service prefill, reduced motion.

### 2026-12-09 (phase 4: checks)
- **Lighthouse 13.7, phone and desktop, light and dark:** performance 99 to 100, accessibility, best practices and SEO 100 in all four runs. Run with the Lighthouse CLI on this machine's Chromium (no Chrome DevTools MCP in this session).
- **Applied (no brand, copy or structure change):** skip link to the content; anchors and tabbed-to fields clear the compact bar; each "Start with this" link names its service for screen readers; balanced heading lines and no one-word last lines; text selection and the input cursor in brand colors; a drawn arrow instead of the "→" character; hover styles only on devices with a mouse, press feedback on chips and the mode toggle; metric-matched Georgia and Arial stand-ins so text does not jump when the fonts load; the form note moved below Send so the button never moves; the idea box never pushes the message past 2,000 characters; at 200% zoom on small phones the menus wrap, long words wrap, the headline scales and the compact bar stays hidden.
- **Notes for Daniel, not applied:** docs/phase4-audit-notes.md (locked items the tools flagged, conversion and AI search notes, what to check on his iPhone).

### 2026-12-09 (Dec 9 design and copy update, from docs/rebuild-spec.md on brand-assets)
- **One blue theme:** light mode, the device-based switch and the mode toggle are gone. brand/tokens.css rewritten to the blue colors (page #111A2B, text #F1EADF, muted #A9B4C6, accent #E48A6E, beige #DAC9A6, buttons #994639, email links #8AB4F8, hairlines #26344F, card borders #3A4C6E, field borders #64789C) and copied unchanged to public/brand/. Light logo files removed from public/brand/. CLAUDE.md and DESIGN.md rewritten to match. tokens.css lives in brand/, which CLAUDE.md marks "do not edit"; the update asked for this change, so it was made there.
- **Chicago first everywhere:** new Chicago-first logo files from brand/logo/, time bar, footer, alt text, Open Graph image (public/og.png remade on blue).
- **New page:** sticky header (Our Approach, What We Do, How We Work, About, "What's Your Idea"), hero with the new copy and the spinning coin, Our Approach pillars, What We Do cards, How We Work steps with the dashboard block, About, What's Your Idea form, footer. Work and the case-study cards removed. Every "V" upright Instrument Serif.
- **/sample-dashboard:** new read-only page for the made-up Harbor Street Bakery, noindex, linked from How We Work.
- **Lead form needs:** customer-experience, brand, marketing, community, other, not-sure (src/worker.js). The old value ai-front-desk is now rejected.
- **Kept from the signature details (Daniel, Dec 9):** clocks strip, drafting lines, "Start with this" shortcuts, stamp on the thank-you card, current-section underline in the header. Dropped: hero idea box, slide-in compact bar.
- **Deviations to confirm:** the coin has no copper-foil sheen (the brand bans gradients and glows; it uses the seal's flat colors). The coin centers on the end of the hero paragraph's widest line, not strictly the last, so it never touches the lines above. The logo's V is italic while page text V is upright, as the update asks.
- **Rust button edge:** 2.7:1 against the page. Kept as is with no ring: a button with a text label is identified by its text, so WCAG 1.4.11 does not require its edge to reach 3:1. Focus ring is accent at 6.8:1.
- **Checks:** Lighthouse 13.7 phone and desktop: home 100/100/100/100 and 99/100/100/100, sample dashboard 100/100/100 with SEO 66 only because it is noindex on purpose. axe-core WCAG 2.2 AA: no violations on either page (the time bar became an aside and the dashboard icon rail a labelled aside, so all content sits in a landmark). Keyboard: every stop has a visible ring and none hides behind the sticky header. No sideways scroll from 160 to 1440 px. Coin never overlaps text; stands still under reduced motion; on desktop it stays hidden until placed so the page does not jump (layout shift 0.008). Still to check on Daniel's iPhone: Safari rendering, the coin spin, the menu.

### 2026-12-09 (Daniel's laptop proofing of the preview)
- **Clocks removed** from the top of the page. The iPhone notch spacing they carried moved to the sticky header.
- **Coin re-centered:** horizontally halfway between the right edge of the hero text and the side of the page, vertically halfway between the top of the headline and the bottom of the buttons. It still shrinks to stay clear of text and drops below the text on phones. At 1280 and 1440 px it is 300 px and sits beside the headline and paragraph; the hairline under the headline runs behind it.
- **"What's Your Idea?"** with a question mark on both buttons, the contact label and the sample dashboard link.

### 2026-12-10 (Daniel's copy changes and dashboard preview)
- **Our Approach heading:** "You're the expert at what you do. We're the experts behind it." Subhead: "We combine real-world experience with the latest technology to build your behind-the-scenes team, so you can grow at your own pace."
- **People first pillar:** "You get a human touch, and nothing goes out in your name without your OK."
- **Dashboard preview on the home page:** now a small window of /sample-dashboard: icon rail, "Harbor Street Bakery", the "Needs your OK" strip with one item, and the three project cards with stage dots and labels. Still tagged "Sample", still links to the full sample. Screen readers hear one description of it, since it is a picture of the page, not a working copy.
- docs/rebuild-spec.md still has the older Our Approach lines; the page follows Daniel's newer words.

### 2026-12-10 (hero guide line)
- **The line under the headline no longer runs through the coin (Daniel):** it now ends just past "activated." (40 px overshoot, like the other drafting lines), and the coin keeps clear of it. Coin centering is unchanged. Side effect: on tablets around 768 px there is no longer room beside the text, so the coin sits below it there, as on phones.

### 2026-12-10 (Daniel's line-wrap and copy notes)
- **Wraps:** the hero's second line runs two lines on laptops (was three). Our Approach heading is one sentence per line from 700 px up, and its subhead wraps to the heading's width, with "behind-the-scenes" kept whole. "Three ways we take work off your plate." fits on one line from tablets up.
- **Copy:** "V is the AI assistant we build into your business." Growth card title "Marketing & partnership strategy".
- **Sign-off:** "Built by Vega. Run by V." is no longer italic; "Vega" stays italic to match the wordmark, V stays upright.
- **Brand card (Daniel picked option 1):** "We design your brand identity, online and offline, and put it everywhere your customers are already looking."

### 2026-12-10 (Daniel's spacing and wrap notes)
- **Header:** more room above and below the logo and links (18 px each on tablets and up, 12 px on phones).
- **Our Approach subhead:** breaks after "technology" from 700 px up.
- **V card:** the first sentence sits on its own line from 700 px up; the rest wraps evenly.
- **Closing line:** "You make the calls." upright, "We do the work." stays italic.
- **About heading (Daniel):** "Meet the founder" replaces "The person behind the work", so the page stays "we" throughout.
- **What We Do heading (Daniel):** "Three ways we give you your time back."

### 2026-12-10 (Daniel's iPhone check)
- **Coin on phones:** the stacked hero coin looked out of place. Wherever the coin has no room beside the hero text (all phones, some tablets), it is hidden and the seal in the header turns instead: only its ring of type rotates (12 s a turn), the V stays upright, still under reduced motion. The header logo is now an inline copy of bbv-lockup-dark.svg (same artwork, ring grouped) so that part can move.
- **Less cramped on phones (layout review with the Impeccable skill; its layout scan found nothing mechanical, the fix is structural):** header logo 56 px tall and header 81 px (was 92), cards 20 px side padding, the contact form no longer sits inside a second box, and the dashboard preview drops its icon rail and stacks its three project cards.
- **TURNSTILE_SECRET:** Cloudflare shows no secrets on the builtbyvega Worker (checked Dec 10). The form will refuse every lead until it is added.

### 2026-12-10 (founder copy)
- **Meet the founder:** Daniel's own copy replaces the draft and its "Draft" marker, split into two paragraphs (career, then NYC to Chicago and who he serves). Words unchanged.

### 2026-12-10 (phones scaled down)
- **Daniel: "words wall to wall, too busy."** Below 600 px: side margins 28 px (were 20), body text 16 px, hero headline 48 px, section headings 32 px, card titles and closing lines a step smaller, 80 px between sections and 40 px between pillars and steps. Form fields keep 16 px text so iPhone Safari does not zoom in on them. Our Approach heading stays one sentence per line down to 320 px.
- **Structured data:** the Person name is now "Dan Vega", matching his bio.

### 2026-12-10 (header seal center, pillar color)
- Header seal on phones: the ring now turns around the seal's center point set inside the SVG (a wrapper group moved to 60,60), not a box the browser works out. iPhone Safari measured that box differently, which made the ring wobble around the V. Checked in Chromium only; WebKit is not installed here, so Daniel confirms on his iPhone.
- Note: in the master files (brand/logo) the V's outline sits about 4.5 units right of the seal's center (out of 120), and more in the mark. Left as is, since brand files are locked. If Daniel wants it optically centered, change it in the master files first.
- Our Approach pillar headings (Partners, not vendors and the rest) are `--beige`.
- The lines between the Our Approach pillars and the How We Work steps are now `--card-line` (the card border color), not `--beige`, so they separate without competing with the headings. tokens.css still describes beige as the pillar rule color; that comment is in the locked brand file and was left as is.

### 2026-12-10 (header coin)
- **Daniel: the V drifts left to right in the header seal on his iPhone.** The spinning-ring approach is dropped. Wherever the hero coin does not show (all phones, some tablets), the header seal is now the desktop coin itself: the same two faces and the same 6 s turn, laid exactly over the lockup's seal, so the V turns with its ring and cannot drift. With reduced motion the still seal shows. This replaces the earlier ring-center fix, which never reached a preview.

### 2026-12-10 (live)
- **Daniel: "go live".** `rebuild` was fast-forwarded into `main` (9eb6a87). Workers Builds deployed it to production at 01:30 UTC (version bcf61689), replacing the Aug 10 page. Bindings DB, LEAD_EMAIL and LEAD_TO are on it.
- Daniel added `TURNSTILE_SECRET` as a secret for Production and Previews in the dashboard (01:37 UTC, version 6e94b67a). Confirmed through the API.
- Test lead sent by Daniel at 01:38 UTC: saved in D1 (lead 1) and the email arrived.
- Thank-you card: "We have your message." is now "We'll be in contact soon." (Daniel). This also settles phase 4 audit note 2.

### 2026-12-10 (after launch)
- Google Search Console: sitemap read successfully, indexing requested for the home page. Bing Webmaster Tools: site was already added; indexing requested.
- Cloudflare redirect rule "Redirect from WWW to root" (301, keeps the query string) added by Daniel; confirmed through the API.
- **Tab icon (Daniel's choice, a brand change):** the brand favicon (rust circle, `#973421`, not a site color) is replaced by the solid mark `bbv-mark-solid-dark.svg` (copper circle, navy V), the only brand option readable on both dark and light browser bars at 16 px. PNGs at 32, 180 and 512 px were rendered from that SVG; the 180 px iPhone icon sits on the page blue. The old favicon files left `public/brand/`; the masters in `brand/` are unchanged.
- Cloudflare Web Analytics was already on (auto install since April 2026) and counts visits on the new site.
- Rate limiting rule "Lead form rate limit" (Daniel, Free plan): `/api/lead`, more than 5 requests in 10 s from one IP is blocked for 10 s. Confirmed through the API.

### 2026-12-10 (structured data)
- JSON-LD expanded with the schema skill: WebSite, Organization (description, email, areas served, three services as Service offers), Person (Founder, bio). Every text value is copied word for word from the visible page and checked by script. Not added: LocalBusiness or ProfessionalService (Google wants a street address, which the site does not show), sameAs (no profile links on the page yet; add LinkedIn when Daniel wants it linked), ratings and reviews (none exist). axe: 0 violations on the home page.

### 2026-12-10 (directory plan)
- `docs/directory-plan.md` and `docs/directory-tracker.csv`, made with the directory-submissions skill and adapted for a services business: three batches (foundations: Google Business Profile, LinkedIn, Bing Places, Apple Business Connect, Crunchbase; agency directories: Clutch, UpCity, DesignRush, Sortlist; local directories), a listing kit and copy at each length, all from site copy. Daniel submits; recommended as a service-area business with the address hidden. Daniel chose the service-area setup and gave the founding year, 2023. Gaps flagged, not filled: privacy policy, reviews.

### 2026-12-10 (copy edits and founder photo)
- Daniel's copy edits: "Technology as a tool" now "AI earns a spot in your business only when it saves time or reaches more customers." (his pick of three; the old line used "it" three times). "The relationship" now his line on evolving with the business. Dashboard line reworded to keep "what needs your OK", which the sample picture shows. Third founder paragraph about the Mets and his Substack (spelled the company's way; link checked by Daniel).
- Founder photo added (reverses the launch-day "no photo"). From Daniel's sharpest original, background removed and replaced with `--line` blue (his pick of three brand blues), 800 px JPEG. Also added as the Person image in structured data. `index.md` updated in the same commit.
- Proof story: `docs/proof-story-spec.md`, a drawn story of the Southside Drops concept (a joke turned into a brand concept in 12 hours with AI tools) for under the hero. In review; not built. Decided: it is presented only as a concept that never launched, here and in any demo (Daniel, Dec 10).

### 2026-12-11 (proof story, preview)
- Built the proof story from `docs/proof-story-spec.md` on the branch: section `#proof` under the hero (hero arrow now points to it), five drawn beats that draw in on scroll, a sketch-to-render slider on the Sakura Bomber, a tally, ten flip cards (sketch to render) with product, concept and tool, the "not final art" caption, and the close. Renders are WebP in `public/images/southside/` (about 210 KB total). `index.md` updated. Checks: axe clean, no overflow at 320 px, reduced motion swaps without spinning, slider works by keyboard. Pushed as a preview version for Daniel to try on his iPhone; not deployed.

### 2026-12-11 (proof story, story player)
- Daniel found the stacked version far too long on phones and asked for it to play like a slideshow when scrolled to, with the renders moving with the narration and a pencil drawing in real time, keeping the whole story (45 to 60 seconds is fine). Rebuilt `#proof` as one frame with seven slides that plays once (about 65 s), then shows Replay. Pause, back, next, dots, tap to pause, swipe. Pauses when off screen or when the tab is hidden. Reduced motion: no autoplay, no pencil, complete slides. Flip cards and slider removed. Each render now shows the tool that made it, and `index.md` lists the same. Checks: axe clean, no sideways scroll at 320 px, iPhone 13 and 1440 px, keyboard and swipe work. Not pushed yet.

### 2026-12-11 (density and heritage pass)
- Daniel: the site took too much space and lacked the heritage feel. Section spacing cut about 40% (desktop 120 to 76 px max, phones 80 to 52 px), each section label numbered in italic serif ("No. 1" to "No. 6"), process steps and approach points become ledger rows on phones. Replaces "generous space" in DESIGN.md and CLAUDE.md. Phone page 11.7 to 10.8 screens, desktop 7.4 to 6.7. Next candidates: smaller dashboard preview and tighter service cards on phones.
- Proof story: tools note under the player removed (each render names its tool); Claude's tool suggestion moved into beat 3. Sakura Bomber holds 3.2 s; slide 5 now sketches the sling bag and wipes the render over it; pencil draws for the whole slide when no render follows; each slide starts empty so no render shows through a change.

- Captions moved under each render (nothing covers a product). Tagline moved out of What We Do into its own ruled band before How We Work, and reworded to "You decide. We do the work." (Daniel: "calls" read as phone calls). Directory listings already submitted still say "You make the calls"; update them when next editing a listing. Dashboard preview on phones: no icon rail, project cards as single rows.

### 2026-12-11 (heritage refinement, after the April page)
- Daniel picked the April 20 coming-soon page as the look to learn from: one big headline, everything else small, page-wide column lines, a mono dateline. Refinement, not a redesign.
- Done: graph-paper idea dropped for April-style columns (12, faint; 6 on phones); wider frame (1360 px); slimmer header; dateline "Taking new projects · Chicago · New York City"; bigger hero (up to 13rem, two lines), smaller subhead; arrow button replaced by a "See the proof" text link; big pale V behind the hero on the right; coin up to 264 px; square corners on buttons, cards, player, renders, photo and fields. Section dividers off.
- Paper (oat background) built as a second preview on branch `paper` for comparison only. Blue stays the brand unless Daniel decides otherwise.
- Next: ledger language in labels and tags (copy, needs Daniel's OK).
- After the first previews: Daniel asked that the whole first screen fit on desktop and take less room. Headline now sized by screen height too (176 px at 1440 by 800, was 208), hero padding cut, pale V sized to the screen. Grid halved again (26%). Fits at 1280 by 720 through 2560 by 1300.

- April layout preview (branches `april` and `april-paper`, comparison only): the April 20 page's arrangement for the whole site. Desktop hero with the headline left and the intro, buttons and coin right; every section gets a left label rail and a hairline on top; services, approach and steps become ruled columns; mono nav; smaller section headings.

- April B rebuilt closer to the April 20 screenshot (Daniel: "still not seeing today's content in April's layout"): "activated." underlined; the intro on the right with a ruled one-line "What's Your Idea?" field (words carry into the form's message) in place of April's email line; What We Do moved up to sit under the hero as April's three-column row (section order changes, so index.md would follow if chosen); the header button stays hidden on desktop while the idea line is on screen.

## Rebuild plan (phases, stop for review after each)
- [x] 1. Repo cleanup
- [x] 2. Sections in spec order, case studies as placeholder cards, light and dark modes with saved toggle
- [x] 3. Lead form: /api/lead Worker route, Turnstile plus honeypot, D1 table, send_email binding (Daniel sets up Cloudflare resources)
- [x] 4. Checks: web-quality-audit in both modes, Impeccable audit and polish, mobile-native, fix-layout-shift, break-ui, cro and ai-seo as audits only

## Launch (done Dec 10, 2026)
- [x] Daniel: D1 database, Turnstile widget, Turnstile secret, recipient (dan@builtbyvega.com)
- [x] D1 ID into wrangler.jsonc, remote migration, real Turnstile site key into the page
- [x] Preview upload and one real test lead end to end

## After launch (done Dec 10)
- [x] Sitemap in Google Search Console and Bing Webmaster Tools
- [x] Cloudflare Web Analytics (already on)
- [x] Rate limiting rule on `/api/lead`
- [x] www redirects to builtbyvega.com
- [x] Plain-text copy for AI tools (live Dec 10, version 8048ccdb): `public/index.md` (the home page's words as Markdown, linked from the page with rel="alternate") and `public/llms.txt`. Same content people see, nothing hidden, so no cloaking risk. Daniel chose this over a hidden AI-only version after reading a summary of Ramp's test, which found Markdown worked best but only on pages AI already cites. Keep both files in step with the page copy.
- [x] Monthly AI visibility check: `docs/ai-visibility-check.md`. A scheduled task ("Monthly AI visibility check (builtbyvega.com)") sends Daniel a push reminder at 1:47 PM Chicago time on the 1st of each month, first on Jan 1, 2027. It only reminds; Daniel asks the tools himself and pastes results for the log.
- Not done, on purpose: a hidden AI-only version of the site (cloaking; see the Dec 10 discussion of Ramp's test).
- docs/rebuild-spec.md rewritten Dec 10 to describe the live site (Daniel asked for it to match). The Claude Doc it started from is still on revision 26 (Dec 9); the Dec 9 file is in git history at b11fd18.

## Open questions for Daniel
- Founder photo: added Dec 10 (see the copy edits entry). Bio copy done Dec 10.
- Case-study picks and real results.

## Dec 11, 2026: one-screen preview (branches one-a, one-c and their paper versions)
- Preview only, not approved. The landing fits one screen like the April 20 page: header (status line, About, a menu button listing every section), the hero with the idea line, and a Contents row of tiles. Each tile opens its section in a panel over the screen (a native dialog). Desktop has no page scroll.
- one-a: 4 tiles (Proof of concept, Our Approach, What We Do, How We Work). one-c: 3 tiles (The proof, What we do, How we work, which holds the approach and the steps).
- Panels add a history entry, so the phone's Back button closes them; Esc, the x button, a click outside and a swipe down on the bar close them too. A shared link like /#process opens that panel.
- Phones: a short contents page (about 1.4 screens); panels are full-height sheets with the close button on top and Next plus What's Your Idea? pinned at the bottom.
- New small labels for Daniel to approve: "Contents", "No. 1 to 4", the tile tags ("7 parts", "4 principles", "3 services", "4 steps · dashboard") and "Next: ...". If a one-screen version is chosen, index.md and the spec need the new order.
- Dec 11, Daniel's review of one-a-paper (the version in focus): sections reordered to Our Approach, What We Do, How We Work, Proof of concept; "See the proof" link and the Contents label removed, with the rule above the tiles; menu icon lines fixed; every card sized to its content and fits one screen with no scroll (checked at 1280x720, 1440x800, 1920x1080); the section name shows once per card (in the bar); the four approach headings in the accent color (Instrument Serif has no bold weight, so bold would be a fake); About photo centered against the text; "Customer experience & marketing" on one line, with the ampersand (also in index.md); Meet V's "Start with this" moved under "Built by Vega. Run by V."; the proof starts playing as soon as its card opens.
- Dec 11, second review of one-a-paper: "Taking new projects" set as an outlined stamp in the accent color; the idea line in one family (label and button in Instrument Sans small spaced capitals, the field in plain text) instead of mono, sans and bold sans; header logo 25% bigger on desktop (60 to 75 px); tile tags aligned on one line; every card opens at the same size with its content centered; Our Approach headline and intro on one line each. Proof slideshow fix: it measured its drawings while its card was closed, which Safari cannot do, so the script stopped before it started (play button dead). It now starts on the card's first open. Reproduced and confirmed fixed with a Safari-like simulation in Chrome; not yet checked on a real iPhone or Mac Safari.
- Dec 11, palette (preview only, on one-a-paper): Daniel chose Ai & Shu (indigo ink #1F2B47 and vermilion #B03A1F on unbleached #F2EDE3) over British Heritage and Kon & Kincha. He wants a dark mode for people whose devices are set to dark, without it feeling like a different brand, so the dark mode is the approved Dec 9 blue theme, unchanged. This reverses the "one theme, no light or dark mode" rule for this preview only; CLAUDE.md, DESIGN.md and brand/ stay as they are until he approves it. The inline header logo takes its colors from the page (indigo and vermilion by day, oat and coral at night); the seal images use preview copies recolored to Ai & Shu (public/brand/*-aishu.svg) by day and the existing dark files at night. Final logo files in the new colors are a brand decision for Daniel. Also: phone logo 56 to 62 px (the most the bar allows beside About and the menu button), the phone status line uses the same stamp as desktop, and the idea button is tighter on phones so the field is not cut off.
- Dec 11, dark mode redone (preview only): Daniel wants dark to look and feel exactly like Ai & Shu, just dark, so it is no longer the Dec 9 blue theme. Night colors: indigo page #141D36, kinari text #F2EDE3, vermilion lifted to #F07A55, pale indigo second ink #A8BCE6, the same vermilion button as by day. A light/dark switch: a sun/moon button in the desktop header and a "Dark mode / Light mode" row in the phone menu. The site follows the device setting until a visitor uses the switch; their choice is then remembered on that browser (localStorage) and the sample dashboard follows it. Night logo images are preview copies recolored from the dark files (public/brand/*-dark-aishu.svg). Accessibility check clean in both modes.

## Dec 11, 2026: one-screen A, third review (preview branch one-a-paper only)
Daniel's notes, applied on desktop and phones:
- The idea line is now a real field: an outlined box, the label in plain sentence case, and "Start a project" as a solid button like every other button. On phones the button sits full width under the box.
- More space between each tile's description and its small tag.
- What We Do: the three service names and "We do the work." are in the accent (brick) color.
- Cards have a Back link beside Next ("Back: Our Approach" on desktop, an arrow box on phones). On small phones Next reads "Next" alone; the card name stays for screen readers.
- How We Work: each step's number now sits on its title line, titles in the accent color, matching the other cards.
- "Taking new projects" is now a link that opens the form (header and phone hero). Recommended by Claude; Daniel to confirm.
No copy changed, so index.md and llms.txt are unchanged.

## Dec 11, 2026: one-screen A, fourth review, phones (preview branch one-a-paper only)
- Phones: About is out of the top bar (it stays in the menu).
- Phone footer: the "Taking new projects" stamp (a link to the form) replaces the seal. The stamp also still opens the hero; Daniel to say whether to keep both.
- How We Work card on phones: tighter steps, scaled to the screen height, so "Your dashboard" and its heading show above the card's foot on first open. Checked on iPhone SE, 12 mini, 11, 12, 14 Plus, 15, 15 Pro Max, Galaxy S8, S9+, S24, Pixel 5 and 7.
- Light mode looking lighter on iPhone than desktop: the page color is the same value on both (#F2EDE3, measured). The difference is the screens (brightness, True Tone, panel type). No color changed.

## Dec 11, 2026: one-screen A, fifth review (preview branch one-a-paper only)
- How We Work on phones: the step words are back to full size; only the spacing tightens, more on shorter screens, so "Your dashboard" shows above the card's foot on every phone checked (iPhone SE through Pro Max, Galaxy, Pixel). On the iPhone SE alone the headline is smaller.
- About card: "Close ×" sits where Next is on the other cards (phones and desktop).
- Phones: the top bar stays at the top while the page scrolls.
- Phones: the "Taking new projects" stamp is out of the hero; it lives in the footer only (Daniel, Dec 11).
- Phones: the contents rows and footer now fill exactly one screen below the hero; the rows grow to fit each phone (Daniel, Dec 11). The script measures the top bar and footer heights for this.

## 2026-12-11: brand book, draft 1
- Daniel asked for a brand book for the site, readable by him and by potential clients as an example of how a brand build starts.
- The designed version is a private claude.ai page (Daniel shares it when he chooses). Repo copies: `docs/brand-book.md` (words and tables) and `docs/brand-book.html` (the same page as the artifact). Both are under docs/, so neither is served.
- Sections: positioning, five values (each with what it costs us), voice and message order, logo, Ai & Shu color with contrast numbers, type, layout and motion, applications, the four-step brand build, and open decisions.
- Marked pending Daniel's sign-off: the Ai & Shu palette and dark mode, the values, objections and positioning statement, logo clear space (a quarter of the seal's width) and smallest sizes (64 px seal, 140 px lockup), and one paper white for the solid stamp (#FAF6EF in the file, #FBF7EF on buttons).
- No site files changed.

## 2026-12-11: palette refined to three colors, light only (preview)
- Daniel's call: too many colors (16 hex values across day and night), Kinari read too dark on desktop and phone, and Ai buzzed beside Shu where they touch (lockup, "Ideas, activated."). Refine, don't replace.
- The palette is now three colors. Paper #FEFCF8 (Silk #FCFAF2 lightened 50% with white, chosen for its warm undertone). Ai #202637 (option D: most of the blue taken out of #1F2B47, so it sits quietly beside vermilion). Shu #B03A1F (unchanged).
- Every other value is Ai mixed into the paper at a set strength and saved as a fixed color: muted 75%, field borders 55%, card lines 28%, hairlines 14%. The second ink (#26416D) is gone; tags, outlines and email links use Ai. Contrast on the paper: text 14.7:1, muted 6.5:1, Shu 5.9:1, field borders 3.5:1, button text 5.9:1.
- Light only (Daniel, Dec 11): dark mode, the light/dark switch and the night logo files are removed. Both pages declare `color-scheme: only light`, Chrome's documented opt-out from forced darkening. Samsung Internet may still darken pages on its own; only a real Samsung phone shows how. The spam check (Turnstile) now uses its light look.
- The preview logo files (public/brand/*-light-aishu.svg) are recolored to the new ink and paper; the solid stamp's white is now the page paper, which settles the two-whites question. brand/ masters are untouched.
- Checks: every panel fits at 1440x800, 1280x720 and 1920x1080; accessibility scan clean on both pages; panel flow, phone header and phone second screen unchanged.
- Later Dec 11 (Daniel): ink changed from Ai #202637 to sumi black #1C1B1A, a soft, very slightly warm black, after an ink test from indigo to pure black. Black has no hue, so it no longer competes with vermilion; sumi and shu is the traditional Japanese seal pairing. Pure black was ruled out as too harsh on near-white paper. Mixes recomputed from sumi: muted #545352 (7.5:1), field borders #82807E (3.8:1), card lines #BFBDBA, hairlines #DEDCD9. Text 16.8:1. Preview logo files recolored. Accessibility scan clean; every panel fits.
- Header (desktop), Daniel Dec 11: the second "Chicago · New York City" beside the status tag is removed, since the lockup already carries the place line in its proper style (it was mono and gray, against the rule that the place line matches the lockup). "About" is now the same size as "Taking new projects" (11 px mono), so the bar reads as the logo plus one label style.
- Type scale (Daniel, Dec 11): a measured audit found 87 text style combinations from 3 fonts. Now one size per kind of text, set as variables at the end of the page's stylesheet: serif subheads all one size (--t-sub; What We Do, the proof headlines, the dashboard heading, the motto, the sign-off and the landing rows join it), sans body 17 px everywhere (--t-body), small text 14 px (--t-small), buttons 16 px (--t-btn), and one mono label style, 12 px with .14em spacing, in ink or vermilion only (--t-label). "Back" now matches "Next" in ink; the proof stats (12, 5, 11, $0) moved from mono to the serif; About's bio is the same gray as every other card's body. The mini dashboard picture keeps its own small sizes. Every panel still fits; accessibility scan clean.

### Dec 11, 2026: brand book version 1 approved
- Daniel approved the Sumi & Shu palette, light only, and the one type scale ("all good"). `docs/brand-book.html` and `docs/brand-book.md` now describe Sumi & Shu: paper #FEFCF8, sumi #1C1B1A, Shu #B03A1F, the four sumi mixes, the measured 93/5/2 color share (60/30/10 kept for posts and print), and the type scale table. Night versions and Kinari/Ai are gone from the book.
- Still open: moving the colors and logo files into the master `brand/` folder, and updating CLAUDE.md and DESIGN.md to match.
- Share image and icons (Daniel, Dec 11): `public/og.png` redrawn in Sumi & Shu, same layout and words as before. Browser tab icon is now the coin back without lettering, with a paper fill so it reads on dark tab bars (`bbv-favicon-aishu.svg`, 32 px PNG). Home screen icon is the full coin back on paper (`bbv-seal-light-aishu-180.png`); the search engine logo uses the 512 px version. The old navy icon files stay in place but are no longer linked.
- Hero (Daniel, Dec 11): "Ideas, activated." is 20% smaller at every screen size (each hero font-size rule multiplied by .8). Panels still fit; phone second screen and dashboard label checks unchanged.
- Brand book cover uses the light seal (outlined) instead of the solid stamp.

### Dec 11, 2026: live, then docs updated
- Daniel's go: one-a-paper fast-forwarded into main (603cc26 to 8ba6841); Workers Builds production build succeeded. builtbyvega.com is now the one-screen layout in Sumi & Shu.
- Docs brought in line with the live site at Daniel's ask ("update docs"): CLAUDE.md, DESIGN.md (rewritten), docs/rebuild-spec.md (structure, design rules, theme decision) and the master brand folder. brand/tokens.css now holds Sumi & Shu and matches public/brand/tokens.css; brand/logo gains the Sumi & Shu masters (lockup, seal, solid stamp, mark, tab icon, PNGs); the Ledger and blue files and the Dec 9 one-pager are marked retired in brand/README.md and kept for reference.
- public/index.md: the proof story moved after How We Work to match the tile order on the page. No words changed.
- Found while making the lockup master: the header's inline lockup gives the seal's V two style attributes, so browsers drop the second one (the same-color stroke that thickens the V). The master file is fixed; the live header still draws the V slightly thinner than the artwork. Waiting on Daniel.
- Header lockup V fixed (Daniel's go): its two style attributes merged into one, so the same-color stroke that thickens the V shows again, matching the master artwork.
- Hero alignment (Daniel, Dec 11, option B of three): on desktop "Ideas, activated." is centered on the right column at its current size (grid `align-items: center`, nudged up .035em so the ink, not the box, is centered). Tops and bottoms are within a few pixels at 1440 and 1920; at 1280 the right column wraps to three lines, so the headline sits centered with even space above and below. Phones unchanged. Every card still fits; panel flow and accessibility scan unchanged.

### Dec 14, 2026
- Lead form confirmed on the redesigned live site: Daniel sent a test lead and it arrived.
- Brand book rebuilt as a small hub (Daniel, Dec 14), after research into brand sites (Mailchimp, Figma, Linear, Spotify, Slack, Uber, Bang & Olufsen) and two design reviews of the long book. A home page (solid Shu block with "Ideas, activated." and "This is our own brand book. A client's book follows the same four steps.", split like the site hero on desktop; at a glance with tap-to-copy color codes, the three fonts and five rules; four chapter tiles; how a client's book is built) and four chapters with a sidebar: Logo, Color, Type, Voice. Words from the approved book; values, positioning and message order wait for phase 2. Downloads, print color codes and the status log were left out (Daniel: unnecessary for now). Content reviewed and approved by Daniel.
- Brand book on the site (Daniel's go to build): `public/brand/index.html`, served at builtbyvega.com/brand/ (/brand redirects there; Cloudflare serves a folder's index.html with a trailing slash). Indexed and in the sitemap. Linked from the Brand builds card ("See our own brand book", same style as "See a sample dashboard") and the footer ("Brand book"); index.md and llms.txt match. Generated by `docs/brand-hub/build.py`. The long Dec 11 book is kept in docs/ as history.
- New design rule (Daniel, Dec 14): one solid Shu block with paper text is allowed per page. Recorded in CLAUDE.md and DESIGN.md.

### Dec 16 to 17, 2026: Southside Drops case study and store concept (branch claude/southside-drops, preview only)
- Daniel's brief (Dec 16): two new pages from his copy doc, used as written. Branch from main; never push to main, merge or deploy; show a preview first.
- `/southside-drops/`: the full case study in the Built by Vega frame (Sumi & Shu, light only, verified under a dark-mode device setting). Sections in his order: opening, the five lines, how we used AI, the calls that shaped it, going to market, the money, the competition, risks and rights, what this means for your business, the closer, sources. Each line's slide keeps its own palette. The concept disclaimer is in the opening, the footer and the store's note.
- Home plate and bat rebuilt from scratch (Daniel: the old one never worked): plain CSS 3D layers and an SVG bat, no library and no external script. Swings once when half on screen; tap to swing again. Reduced motion: the bat rests across the plate and nothing moves.
- Closer "What's your idea?": the fallback form (idea, name, email) posts to the existing /api/lead with need "Not sure yet" and "(From /southside-drops)" in the message. A "Get a first take" button appears only when `/api/idea` is on. `/api/idea` (src/idea.js) calls the Claude API (Haiku, low effort, short reply in our voice, no invented facts) and stays off until Daniel sets two Worker secrets, `ANTHROPIC_API_KEY` and `IDEA_DAILY_LIMIT` (his hard cap, calls per day, counted in a new D1 table, migration 0002). Same-origin, honeypot and Turnstile checks as the lead form.
- `/southside-drops/shop/`: the store concept in the Southside Drops brand (black, silver, white, one red slash; Anton, Archivo, Noto Sans JP). Next drop with a countdown that shows "--" until Opening Day has a date, the five collections, 11 product cards, the drop calendar. Every Buy and waitlist button opens a "This is a concept" note; no checkout, cart, sign-up or data collection. "Concept by Built by Vega" at the top and bottom returns to the case study.
- Home page: Proof slide 7 gains "Read the full case study" beside "What's Your Idea?". index.md, llms.txt and the sitemap match.
- Renders: the 10 on main plus the Shogun hat (render_03 from drv721/murakami, as WEBP). Fixes in code only where the type is real: 無慈悲 set in real type beside the Merciless render. The jersey still shows 55 until Daniel picks 5 or 55; hoodie and jersey backs and the sling strap can't be fixed in code.
- Checks: Lighthouse accessibility 100 and SEO 100 on both pages, phone and desktop; axe clean (only checks it can't finish over images); concept palettes measured, every text pair 4.5:1 or better; iPhone 13 and 1440 screenshots, no sideways scroll; home panels still fit at 1280x720, 1440x800 and 1920x1080 and open and close as before; local Worker: both pages and assets serve, /api/idea reports off, the fallback form saves a lead.
- Brand notes, not applied: (1) the concept colors sit in public/southside-drops/concept.css, outside tokens.css, and the shop uses fonts outside the three; both are scoped to the concept per the brief and need Daniel's sign-off as an exception. (2) The Shogun hat's "SX" mark may read as a Sox logo. (3) The kanji are waiting on a native speaker's review.
- Open for Daniel: 5 or 55; who reviews the kanji; whether $45 is right; the spend cap; when to set the secrets and apply migration 0002 to the live database.
- Dec 17, after Daniel's preview review: the "Read the full case study" link moved from slide 7 into the Proof player's control bar, so it shows on every slide (on phones it sits on its own line under the controls; the controls keep their round shape). "Next drop · Drop 01" removed from the store hero. The swinging bat removed (Daniel: kill it unless it can look professional; a flat drawn bat can't); the home plate stays and settles into place once, still under reduced motion.
- Dec 17: the whole home plate box is gone (Daniel). In its place, the Southside Drops logo Daniel picked from three directions (B): a red seal with 南側 ("south side") beside SOUTHSIDE over DROPS, in Anton and the Shogun palette, on a black tile. Vector outlines in `public/southside-drops/logo.svg`, drawn by `docs/southside/logo.py`. The kanji 南側 joins the list waiting on a native speaker's review. concept.css now allows the red on the slash and the logo seal.
- Southside Drops went live Dec 16 (Chicago time): main fast-forwarded to 63a2c2a, Cloudflare version fb2322b0 at 100%.

### Dec 17, 2026: Southside Drops fixes after go-live (preview)
- Jersey number: Murakami wears No. 5 with the White Sox, so the Shogun jersey render's 55 now reads 5. No copy, alt text or product name said 55. The fix keeps one of the render's own silver 5s, centered, over fabric copied from lower on the same jersey; no AI image tool. The front chest still has a garbled AI patch that starts with a 5. Daniel approved the edited render on Dec 17 (keep the 5).
- Shinobi: 忍 becomes 忍び (the word, not the single character) in real type: the Shinobi kanji chip on the case study, and the Shinobi tile and product heading on the store. び added to the Noto Sans JP subset. The snapback render has two drawn, garbled characters on its side; left as is.
- AI first take: src/idea.js has Daniel's new instructions (community first, real people as the story, partners, rituals, earned attention, honest seeds; never a name or a promised result; three worked examples). Nothing else in the file changed. Still off: no key, no daily cap, migration 0002 not applied.
- Left alone at Daniel's word: 南側 in the logo, 速 on the Shinobi line, the $45 price.

### Dec 17, 2026: Privacy page (branch privacy, not live)
- New page public/privacy/index.html at /privacy/, written by hand. Daniel's copy word for word; the effective date stays the visible placeholder [DATE THE PAGE GOES LIVE] until he gives the date with his go. Contact address on the page: privacy@builtbyvega.com.
- Look: the home page's tokens.css link, Google Fonts link, header lockup, footer (seal on desktop, the "Taking new projects" stamp on phones) and type scale (--t-* plus the section title size). One readable column on the twelve-column sheet. Indexable, canonical https://builtbyvega.com/privacy/, added to sitemap.xml.
- Footer link "Privacy" after "Brand book" on the home page (index.md lists it with the form and email) and on the Southside Drops case study (through build.py). The store concept gets none: it collects nothing. The brand book gets none for the same reason, for now.
- Retention, Daniel's call: no auto-delete in the site. A weekly check outside the site asks Daniel, then messages are deleted from D1 and the inbox; the copy now says "We review form messages after 30 days" instead of promising automatic deletion.
- Still open before go-live: privacy@builtbyvega.com must exist and reach Daniel; the live pages carry no Cloudflare Web Analytics beacon in their HTML.
- Go-live, Dec 17, 2026, on Daniel's go: effective date set to December 17, 2026 (no placeholder or em dash left on the page). Settled before go-live: privacy@builtbyvega.com works (Daniel's test emails arrived) and Cloudflare Web Analytics is on (Enable excluding EU; the beacon is added by Cloudflare at the edge), so the analytics sentence stays. Checks before the push: home fits one screen at 1280x720, 1440x800 and 1920x1080, every panel fits, no overflow on iPhone, the Privacy footer links on the home page and case study open /privacy/. Main fast-forwarded to the privacy branch.
