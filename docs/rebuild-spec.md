# builtbyvega.com rebuild spec

> Current as of Dec 11, 2026: describes the live site. It started as a copy of the Claude Doc "builtbyvega.com rebuild spec" (revision 26, Dec 9, 2026), with the brand files at `brand/` in the repo and one case-study candidate left out. Since then it has been updated in the repo to match what Daniel approved while proofing and what went live. The Claude Doc itself is still on revision 26. The Dec 9 version of this file, including the "Update for Claude Code (Dec 9)" brief, is in git history (commit b11fd18); the Dec 10 version (blue theme, long scrolling page) is at commit 603cc26.

## Goal

The site's job, in Daniel's words: "a reputation builder / verifier and as a lead gen for business should I market it." Proof first, sales second. Almost no one has seen the current site, so nothing on it needs to carry over for continuity.

## Where things stand (Dec 11, 2026)

- **Live:** builtbyvega.com, deployed Dec 10 from `main` and redesigned Dec 11 (one screen plus cards, Sumi & Shu) by Workers Builds (Cloudflare Worker `builtbyvega`, static assets from `public/`, no build step). Every push to `main` deploys to production; other branches upload preview versions. Deploys need Daniel's go.
- **Lead form:** working end to end (D1, email, Turnstile, rate limit) as of Dec 10; the Dec 11 redesign did not change the form code, and a test lead from a phone on the new design is still to be sent. See Lead form below and `docs/cloudflare-setup.md`.
- **Search:** sitemap read by Google Search Console and Bing Webmaster Tools; indexing requested Dec 10. www.builtbyvega.com redirects (301) to builtbyvega.com.
- **Measurement:** Cloudflare Web Analytics (no cookies). A monthly AI visibility check (`docs/ai-visibility-check.md`) with a reminder on the 1st.

## Page structure (one screen plus cards, in this order)

Since Dec 11 the landing fits one screen: header, hero and a row of four section tiles. Each tile opens its section as a card over the screen (details in DESIGN.md, "Layout"). The tile order is Our Approach, What We Do, How We Work, Proof of concept; About and What's Your Idea? open from the header, the hero and the cards. The words of every section are in `public/index.md`.

1. **Header:** lockup logo (its seal turns as the coin), the "Taking new projects" stamp (links to the form), About, and a menu button listing every section. No mode toggle. On phones About is in the menu and the stamp in the footer.
2. **Hero:** "Ideas, activated." with "activated." in italic Shu, underlined. Under it: "You have the idea, we bring it to life." then "Whether it's a new product or service, a community project or the next chapter of a business you already run." Then the idea line: the label "What's Your Idea?", a field ("A few words is plenty") and a "Start a project" button that carries the words into the form. No hero coin.
2b. **Section tiles:** 01 Our Approach ("4 principles"), 02 What We Do ("3 services"), 03 How We Work ("4 steps · dashboard"), 04 Proof of concept ("7 parts"): the Southside Drops story as a slideshow (`docs/proof-story-spec.md`).
3. **Our Approach:** heading "You're the expert at what you do. We're the experts behind it." Line: "We combine real-world experience with the latest technology to build your behind-the-scenes team, so you can grow at your own pace." Four pillars, headings in the accent color: "Partners, not vendors" (We learn how your business runs before we recommend anything. Your goals set the plan, not our tool list.), "Results you can see" (Every project starts with your definition of success: more leads, faster replies, hours back in your week. Then we measure against it.), "Technology as a tool" (AI earns a spot in your business only when it saves time or reaches more customers.), "People first" (You get a human touch, and nothing goes out in your name without your OK.).
4. **What We Do:** "Three ways we give you your time back." Card 01, Customer experience and marketing: "Meet V", "V is the AI assistant we build into your business. It answers customers, follows up on leads and keeps your marketing on schedule, even when you're busy." and "Built by Vega. Run by V." (not italic). Card 02, Brand: "Brand builds", "We design your brand identity, online and offline, and put it everywhere your customers are already looking." Card 03, Growth: "Marketing & partnership strategy", "For a growing business or a community project, we find where your people are, then build the campaigns and partnerships that bring them to you." Each card has a "Start with this" link that opens the form with that need picked. Closing line "You decide. We do the work." with "You decide." upright. No prices.
5. **How We Work:** "Four steps, no surprises." 01 A conversation (We learn your business and where the work piles up.), 02 A plan in writing (Scope and timeline, agreed before any work starts.), 03 The build (Tested on real situations before it goes live.), 04 The relationship (Your success is vital to our mission, so our work evolves to meet the needs of your growing business.). Under the steps, a dashboard block: label "Your dashboard", heading "You see every step.", text "Every client receives a private dashboard detailing each step of the project: where it stands, what's next and what needs your OK.", a small window of the sample dashboard marked "Sample" (icon rail, "Harbor Street Bakery", one "Needs your OK" item, three project cards with stage dots) and a link "See a sample dashboard".
6. **About:** heading "Meet the founder". Three paragraphs by Daniel: "Dan Vega is a career marketer, specializing in branding, marketing, partnerships, customer acquisition & social impact. Combining his decades of experience with the latest tools and resources, Dan builds programs and campaigns that just make sense." and "A native of NYC, Dan now calls Chicago home and is devoted to allowing small business owners and nonprofits to focus on what they do best, serving their communities." and "In his spare time, Dan is a passionate NY Mets fan, sharing his thoughts and opinions on his Substack." ("Substack" links to https://substack.com/@metboogie, checked by Daniel.) Headshot `public/images/dan-vega.jpg` (800 px, background replaced with `--line` blue, thin `--card-line` border) beside the text from 800 px, above it on phones; also the Person `image` in structured data (Daniel, Dec 10).
7. **What's Your Idea? (contact):** heading "Let's find the work you shouldn't be doing yourself.", the lead form (below) and "Or write to dan@builtbyvega.com".
8. **Footer:** seal (the "Taking new projects" stamp on phones), "Chicago · New York City" in the lockup's place-line style, email, year.
9. **Sample dashboard page (/sample-dashboard):** made-up business "Harbor Street Bakery", labeled "Sample: made-up business and data" and "Read-only view". Icon rail, a "Needs your OK" strip, a card per project on the four How We Work stages, and a project view with a stage timeline, items and a change log. noindex. A "What's Your Idea?" link at the bottom.
10. **For AI tools:** `/index.md` repeats the home page's words as Markdown (linked from the page with rel="alternate") and `/llms.txt` gives a short summary with links. Same content people see, nothing hidden. Both change whenever the page copy changes.

## Design rules

The look is set by `brand/` and applied as described in `DESIGN.md`; this is the summary.

- **Files:** `brand/` holds the master logo SVGs and PNGs, favicons and font licenses; `public/brand/` holds unchanged copies of only the files the site uses. Every logo with a place line reads Chicago first.
- **Colors (Sumi & Shu, light only):** only the variables in `brand/tokens.css`. Paper #FEFCF8, sumi ink #1C1B1A for text, headings, outlines, tags and email links, Shu #B03A1F for labels, italic words, numbers, links and buttons (paper text on Shu). Fixed mixes of sumi into paper: muted text #545352, field borders #82807E, card borders and rules #BFBDBA, hairlines #DEDCD9. No dark mode; both pages declare `color-scheme: only light`. No hex values in the page itself.
- **Type:** Instrument Serif for headings, Instrument Sans for body and buttons, JetBrains Mono for small labels. V is always upright Instrument Serif, like the logo V, even inside sans text.
- **Logo:** the Sumi & Shu files (`*-light-aishu`). Lockup inlined in the header, outlined seal in the footer, solid Shu stamp as the coin's face and the thank-you stamp. Tab icon: the small mark with a paper fill (`bbv-favicon-aishu.svg`, 32 px PNG); iPhone home screen and structured data: the full seal on paper (180 and 512 px). The place line matches the lockup line wherever it appears: Instrument Sans 600, wide tracking, accent color, Chicago first.
- **Coin:** two sides, solid stamp on the front and the outlined seal on the back, turning continuously at an even speed, one full turn every 6 seconds, no pauses, and still under reduced motion. It is the header lockup's seal; there is no hero coin. Flat colors, no foil sheen.
- **Cards:** no fill, thin border, square corners. Every section card fits one screen on desktop with no scroll.
- **Type scale:** one size per kind of text: serif subheads 22 to 28 px, body 17 px, buttons 16 px, small text 14 px, mono labels 12 px. The hero headline is sized by the screen.
- **Contrast (on the paper):** text 16.8:1, muted 7.5:1, accent 5.9:1, field borders 3.8:1, button text on Shu 5.9:1. Accessibility scan (axe): 0 violations on both pages.
- **Feel:** modern with a heritage look, a printed program on warm paper. Thin rules, numbered sections, no gradients, glows or shadows.
- **Voice:** write as "we", which reads as a larger business with more resources, and avoid "I" wherever possible. Daniel's bio is written about him by name. No em dashes. Name V only where the page explains what V is (the What We Do card), never in the hero, header or footer.

## Lead form

- **Fields:** name, email, business (optional), what they need (Customer experience, Brand, Marketing, Community project, Something else, Not sure yet), and a short message. A hidden honeypot field `website`.
- **Delivery:** the Worker route `/api/lead` checks the origin, the honeypot, the fields and the Turnstile token, saves the lead to D1 `builtbyvega-leads`, and emails dan@builtbyvega.com from forms@builtbyvega.com through the `send_email` binding locked to that address.
- **Spam guards:** Cloudflare Turnstile (widget "builtbyvega.com contact form", Managed; secret `TURNSTILE_SECRET` on the Worker for Production and Previews), the honeypot, and a Cloudflare rate limiting rule: more than 5 requests in 10 s from one IP to `/api/lead` is blocked for 10 s.
- **After sending:** a thank-you card on the page: "Thank you." then "We'll be in contact soon."

## SEO and AI search

Title "Built by Vega | Ideas, activated.", meta description from the hero lines, canonical URL, Open Graph image made from the lockup, the favicon set, structured data (WebSite; Organization with the hero lines as description, email, Chicago and New York City as areas served, and the three What We Do services word for word; Person "Dan Vega", Founder, with the first bio paragraph; facts only from the page, no address, ratings or reviews), robots.txt (Cloudflare manages it and adds an AI-training opt-out; AI search crawlers are not blocked) and sitemap.xml, one h1, alt text on every image, Cloudflare Web Analytics. For AI tools: `/index.md` and `/llms.txt` as above. A hidden AI-only version of the site was considered and turned down (Daniel, Dec 10): showing bots content people cannot see is cloaking.

## Decisions and open questions

- **Theme:** Sumi & Shu, light only (Daniel, Dec 11, 2026), replacing the Dec 9 blue theme. Ink went from indigo to sumi black because indigo buzzed beside vermilion; dark mode was built and then dropped.
- **Place order:** Chicago first, then New York City, everywhere including the logo files.
- **Case studies:** off the launch page; Daniel adds them later, with real results only. Candidates: the Laney Belle library app, Mets360 charts and Instagram carousel, Southside Drops, R.E.D., My Plan.
- **V:** the What We Do card names V as one offer: answering customers, following up on leads and keeping marketing on schedule.
- **Taglines:** "Ideas, activated." stays in the hero. "Built by Vega. Run by V." stays only on the V card, never in the header or footer.
- **Dashboard:** every client gets a private, read-only dashboard. The site shows only the sample; the real dashboard is its own project.
- **Leads:** settled, dan@builtbyvega.com.
- **Settled at launch:** outlined cards (no fill); the founder copy (Daniel's); "Partners, not vendors" kept. Founder photo first left out, then added Dec 10 at Daniel's ask.
- **Open:** case studies, and getting Built by Vega mentioned on the sites AI tools already cite (see `docs/ai-visibility-check.md`).
