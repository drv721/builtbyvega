# builtbyvega.com rebuild spec

> Copy of the Claude Doc "builtbyvega.com rebuild spec", revision 26, taken Dec 9, 2026. Two changes from the doc: the brand files live in `brand/` at the repo root (the doc points to a project folder outside the repo), and one case-study candidate that isn't cleared for public mention is left out.

Dec 9, 2026 · For Claude Code, from the drv721/builtbyvega repo. Matches the blue mockup of Dec 9.

## Goal

The site's job, in Daniel's words: "a reputation builder / verifier and as a lead gen for business should I market it." Proof first, sales second. Almost no one has seen the current site, so nothing on it needs to carry over for continuity.

## What the repo is today (checked Dec 8)

- **Stack:** one hand-built index.html (inline CSS and JS, Google Fonts only), served as static assets by a Cloudflare Worker named builtbyvega. Last push Aug 10, 2026 (v15). No build step.
- **Live:** builtbyvega.com serves that page, with a "Notify me" box that saves nothing and the address hello@builtbyvega.com.
- **Problem:** wrangler.jsonc serves the whole repo root, so README.md and the other docs are public (builtbyvega.com/README.md loads).
- **Keep:** the Worker and domain, single-file approach, mobile first (iPhone Safari), reduced-motion support, the "real data only" rule, "deploy needs Daniel's go".
- **Replace:** the navy and orange palette, EB Garamond and Inter, the CSS split V, wave divider, flip cards, the hour-based theme switch, the notify box, and the brand rules in CLAUDE.md and DESIGN.md, which now describe the old brand and would steer a build the wrong way.

## Page structure (one page, in this order)

1. **Header (sticky):** lockup logo, then the menu Our Approach, What We Do, How We Work, About, and a "What's Your Idea" button. No mode toggle.
2. **Hero:** "Ideas, activated." with "activated." in italic. Under it, word for word: "You have the idea, we bring it to life." then on its own line "Whether it's a new product or service, a community project or the next chapter of a business you already run." A "What's Your Idea" button (to the form) and a round down-arrow button (to Our Approach). Beside the text, the coin (see Design rules).
3. **Our Approach:** heading "You run your business. We run the rest." and the line "We use technology to build your behind-the-scenes team, so you can grow at your own pace." Four pillars with these lines: "Partners, not vendors" (We learn how your business runs before we recommend anything. Your goals set the plan, not our tool list.), "Results you can see" (Every project starts with your definition of success: more leads, faster replies, hours back in your week. Then we measure against it.), "Technology as a tool" (We use AI where it saves time or reaches more customers, and skip it where it doesn't.), "People first" (Your customers get a human touch, and nothing goes out in your name without your OK.).
4. **What We Do:** "Three ways we take work off your plate." Card 01, Customer experience and marketing: "Meet V", "V is the assistant we build into your business. It answers customers, follows up on leads and keeps your marketing on schedule, even when you're busy." and "Built by Vega. Run by V." Card 02, Brand: "Brand builds", "We design your brand identity, online and offline, and make sure customers can find you." Card 03, Growth: "Marketing and partnership strategy", "For a growing business or a community project, we find where your people are, then build the campaigns and partnerships that bring them to you." Closing line "You make the calls. We do the work." No prices at launch.
5. **How We Work:** "Four steps, no surprises." 01 A conversation (We learn your business and where the work piles up.), 02 A plan in writing (Scope and timeline, agreed before any work starts.), 03 The build (Tested on real situations before it goes live.), 04 The relationship (We keep improving it as your business grows.). Under the steps, a dashboard block: label "Your dashboard", heading "You see every step.", text "Every client gets a private dashboard that shows where each project stands, what's next and what needs your OK.", a small preview marked "Sample" and a link "See a sample dashboard".
6. **About:** heading "The person behind the work". Founder copy about Daniel by name: partnerships and sponsorships at Metro, now building AI products for businesses, from Chicago to New York City. Daniel writes or approves every line. No photo.
7. **What's Your Idea (contact):** heading "Let's find the work you shouldn't be doing yourself.", the lead form (below) and "Or write to" the address that gets leads.
8. **Footer:** seal, "Chicago · New York City" in the lockup's place-line style, email, year.
9. **Sample dashboard page:** its own page, linked from How We Work, showing a made-up business (the mockup uses Harbor Street Bakery) and labeled "Sample: made-up business and data" and "Read-only view". Icon rail, a "Needs your OK" strip, a card per project on the four How We Work stages, and a project view with a timeline, items and a change log. A path like /sample-dashboard is my suggestion.

## Design rules (from the brand folder)

- **Files:** `brand/` at the repo root holds the logo SVGs and PNGs, favicons and font licenses. Since Dec 9 every logo with a place line reads Chicago first. tokens.css still describes light and dark modes with periwinkle, so the colors below replace it.
- **Colors (one theme, no light or dark mode):** page #111A2B, text #F1EADF, muted text #A9B4C6, accent #E48A6E for labels, italic words, step numbers and links, beige #DAC9A6 for the rules above pillars and steps, tag outlines and the arrow button ring, buttons #994639 with #F1EADF text, email links #8AB4F8, hairlines #26344F, card borders #3A4C6E, form field borders #64789C. No periwinkle anywhere.
- **Type:** Instrument Serif for headings, Instrument Sans for body and buttons, JetBrains Mono for small labels. Syne is out everywhere. V is always upright Instrument Serif, like the logo V, even inside sans text.
- **Logo:** dark-background lockup in the header, seal in the footer, small mark under about 64 px, favicon.svg plus the 32, 180 and 512 PNGs. The place line matches the locked lockup line wherever it appears: Instrument Sans 600, wide tracking, accent color, Chicago first.
- **Coin:** the hero stamp is a two-sided copper foil coin, solid stamp on the front and the logo seal on the back, spinning continuously at an even speed, one full turn every 6 seconds (no pauses), and still under reduced motion. Center it horizontally between the end of the hero paragraph's last line and the right edge of the viewport, and vertically on the paragraph and buttons. On narrow screens it drops below the text. It never overlaps text.
- **Cards:** no fill, thin border; the V card has a 3 px beige top rule.
- **Contrast (checked Dec 9 on #111A2B):** text 14.6:1, muted 8.3:1, accent 6.8:1, beige 10.7:1, email links 8.3:1, button text on rust 5.3:1, field borders 3.9:1. The rust button's edge against the page is 2.7:1; the audit decides whether it needs a lighter fill or a ring.
- **Feel:** modern with a heritage look. Generous space, thin rules, no gradients or glows.
- **Voice:** write as "we", which reads as a larger business with more resources, and avoid "I" wherever possible. Name V only where the page explains what V is, such as the services block. Never use V in the hero or anywhere a visitor would ask "who's V?".

## Lead form

- **Fields:** name, email, business, what they need (customer experience, brand, marketing, community project, something else, not sure yet), short message. Spam guard: Cloudflare Turnstile plus a hidden honeypot field.
- **Delivery (recommendation):** add a small Worker route /api/lead that checks the Turnstile token, saves the lead to a D1 database, and emails Daniel's builtbyvega address (believed to be dan@builtbyvega.com; it forwards to another inbox) through a send_email binding locked to that one destination_address. Cloudflare's docs say free-plan sends go only to verified addresses, which fits, and the sender must be on an onboarded domain, so builtbyvega.com needs email set up first. Before building, confirm the exact address and how its forward is set up, and test whether the binding accepts it or needs the verified inbox it forwards to.
- **After sending:** a thank-you message on the page, nothing else.

## SEO basics

Title and meta description, canonical URL, Open Graph image made from the lockup, the favicon set, Person and Organization structured data, robots.txt and sitemap.xml, one h1, alt text on every image, Cloudflare Web Analytics (the repo's August decision log says "deliberate + transparent").

## Build checklist for Claude Code

1. Work on a branch. Never deploy or push to main without Daniel's go.
2. Move the site into a public/ folder and point assets there, so the docs stop being served.
3. Rewrite CLAUDE.md and DESIGN.md for the new brand; log the change in REBUILD.md.
4. Copy the brand files from `brand/` into public/brand/ (only the files the site uses).
5. Build the sections above, the sample dashboard page included, with placeholder slots wherever Daniel's words or results are still missing.
6. Build /api/lead, D1 table and Turnstile; test a real submission end to end.
7. Run a WCAG 2.2 AA accessibility audit on the blue page (contrast, focus states, keyboard use, screen reader labels), then check iPhone Safari and reduced motion.
8. Upload a preview version for Daniel; deploy only after his yes.

## Decisions and open questions

- **Theme:** blue is the only theme. In Daniel's words: "it won't be a dark mode - blue will be the default."
- **Place order:** Chicago first, then New York City, everywhere including the logo files.
- **Case studies:** off the launch page; Daniel adds them later. Candidates: the Laney Belle library app, Mets360 charts and Instagram carousel, Southside Drops, R.E.D., My Plan.
- **V:** the What We Do card names V as one offer: answering customers, following up on leads and keeping marketing on schedule.
- **Taglines:** "Ideas, activated." stays in the hero. "Built by Vega. Run by V." stays only on the V card, never in the header or footer. The older line "We handle the work your business can't skip, so you can focus on what you do best." is no longer on the page.
- **Dashboard:** every client gets a private, read-only dashboard. The site shows only the sample; the real dashboard is its own project.
- **Leads:** go to Daniel's builtbyvega address, which forwards to another inbox. Open: confirm the exact address (the mockup shows dan@builtbyvega.com).
- **Still open:** flat cards versus outlined cards, the founder copy, and the pillar name "Partners, not vendors" (my wording).

## Update for Claude Code (Dec 9)

Paste this into the Claude Code session on drv721/builtbyvega. It covers everything that changed since the build started.

```text
Design and copy changes from Daniel, Dec 9. Work on the rebuild branch. Don't push to main or deploy without Daniel's go.

1. ONE THEME. Remove light mode, the prefers-color-scheme rule and any mode toggle. Colors: page #111A2B, text #F1EADF, muted text #A9B4C6, accent #E48A6E (labels, italic words, step numbers, links), beige #DAC9A6 (rules above pillars and steps, tag outlines, arrow button ring), buttons #994639 with #F1EADF text, email links #8AB4F8, hairlines #26344F, card borders #3A4C6E, form field borders #64789C. No periwinkle. Cards have no fill; the V card has a 3px beige top rule. Update tokens.css, CLAUDE.md and DESIGN.md to match, and log the change in REBUILD.md.

2. PLACE ORDER. Chicago first everywhere: "Chicago · New York City". Use the Chicago-first logo files in brand/logo/ on the brand-assets branch (seal, solid seal, lockup, SVG and PNG). Favicons and the mark are unchanged. The place line always matches the lockup line: Instrument Sans 600, wide tracking, accent color.

3. TYPE. Instrument Serif headings, Instrument Sans body and buttons, JetBrains Mono small labels. Every "V" is upright Instrument Serif, like the logo V, even inside sans text.

4. HEADER. Sticky. Lockup logo, then menu: Our Approach, What We Do, How We Work, About, and a "What's Your Idea" button. "What's Your Idea" replaces "Start a project" everywhere.

5. SECTION ORDER. Hero, Our Approach, What We Do, How We Work, About, What's Your Idea, Footer. Remove Work and the case studies for now.

6. HERO. "Ideas, activated." ("activated." in italic accent). Then "You have the idea, we bring it to life." and on its own line "Whether it's a new product or service, a community project or the next chapter of a business you already run." Buttons: "What's Your Idea" (to the form) and a round down-arrow button to Our Approach.

7. HERO COIN. A two-sided copper foil coin: solid stamp on the front, logo seal on the back, spinning continuously at an even speed (linear, one full turn every 6s, no pauses), not flipping; still under prefers-reduced-motion. Center it horizontally between the end of the hero paragraph's last line and the right edge of the viewport, and vertically on the paragraph plus buttons. On narrow screens it drops below the text. It must never overlap text.

8. OUR APPROACH. Heading "You run your business. We run the rest." Line: "We use technology to build your behind-the-scenes team, so you can grow at your own pace." Pillars:
- Partners, not vendors: We learn how your business runs before we recommend anything. Your goals set the plan, not our tool list.
- Results you can see: Every project starts with your definition of success: more leads, faster replies, hours back in your week. Then we measure against it.
- Technology as a tool: We use AI where it saves time or reaches more customers, and skip it where it doesn't.
- People first: Your customers get a human touch, and nothing goes out in your name without your OK.

9. WHAT WE DO. "Three ways we take work off your plate."
- 01 Customer experience and marketing. "Meet V": V is the assistant we build into your business. It answers customers, follows up on leads and keeps your marketing on schedule, even when you're busy. Then "Built by Vega. Run by V."
- 02 Brand. "Brand builds": We design your brand identity, online and offline, and make sure customers can find you.
- 03 Growth. "Marketing and partnership strategy": For a growing business or a community project, we find where your people are, then build the campaigns and partnerships that bring them to you.
Closing line: "You make the calls. We do the work." No prices.

10. HOW WE WORK. "Four steps, no surprises."
- 01 A conversation: We learn your business and where the work piles up.
- 02 A plan in writing: Scope and timeline, agreed before any work starts.
- 03 The build: Tested on real situations before it goes live.
- 04 The relationship: We keep improving it as your business grows.
Under the steps, a dashboard block: label "Your dashboard", heading "You see every step.", text "Every client gets a private dashboard that shows where each project stands, what's next and what needs your OK.", a small preview marked "Sample", and a link "See a sample dashboard" to /sample-dashboard.

11. SAMPLE DASHBOARD PAGE (/sample-dashboard). Made-up business "Harbor Street Bakery". Badges "Sample: made-up business and data" and "Read-only view". Icon rail, a "Needs your OK" strip, a card per project on the four How We Work stages (Brand refresh: The build; Online orders and replies: The plan; Holiday email campaign: Live), and a project view with a stage timeline, items and a change log. All data must read as obviously sample. noindex.

12. ABOUT. Heading "The person behind the work". Founder copy is a placeholder for Daniel to write or approve; it ends "from Chicago to New York City." No photo.

13. WHAT'S YOUR IDEA (contact). Heading "Let's find the work you shouldn't be doing yourself." Lead form plus "Or write to" the leads address. Form "What do you need?" options: Customer experience, Brand, Marketing, Community project, Something else, Not sure yet.

14. FOOTER. Seal, "Chicago · New York City", email, year.

15. ACCESSIBILITY. Run a WCAG 2.2 AA audit with the web-quality-skills accessibility skill: contrast, focus states, keyboard use, labels. Measured on #111A2B: text 14.6:1, muted 8.3:1, accent 6.8:1, beige 10.7:1, email 8.3:1, button text 5.3:1, field borders 3.9:1. The rust button's edge is 2.7:1 against the page; decide whether it needs a lighter fill or a ring. Then check iPhone Safari and reduced motion.

16. When done, upload a preview for Daniel. Report what changed and anything you couldn't do.
```

## As launched (Dec 10, 2026)

Added in the repo after launch; not part of the Claude Doc. The site went live on Dec 10. Daniel changed some copy and design while proofing the previews, so where this list and the sections above differ, this list is what is live.

- **Button and labels:** "What's Your Idea?" with a question mark, everywhere.
- **Our Approach:** heading "You're the expert at what you do. We're the experts behind it." Line: "We combine real-world experience with the latest technology to build your behind-the-scenes team, so you can grow at your own pace." People first: "You get a human touch, and nothing goes out in your name without your OK." The four pillar headings are beige.
- **What We Do:** heading "Three ways we give you your time back." V card: "V is the AI assistant we build into your business." Signoff "Built by Vega. Run by V." is not italic. Brand card: "We design your brand identity, online and offline, and put it everywhere your customers are already looking." Growth card title: "Marketing & partnership strategy". Closing line: "You make the calls." is upright.
- **How We Work:** the dashboard preview is a small window of the sample dashboard: icon rail, "Harbor Street Bakery", one "Needs your OK" item and three project cards with stage dots.
- **About:** heading "Meet the founder". Two paragraphs by Daniel: "Dan Vega is a career marketer, specializing in branding, marketing, partnerships, customer acquisition & social impact. Combining his decades of experience with the latest tools and resources, Dan builds programs and campaigns that just make sense." and "A native of NYC, Dan now calls Chicago home and is devoted to allowing small business owners and nonprofits to focus on what they do best, serving their communities." No photo.
- **After sending:** "Thank you." then "We'll be in contact soon."
- **Removed:** the clocks strip at the top of the page.
- **Coin:** placed by a script between the hero text and the page edge. Where there is no room (all phones, some tablets), the header seal becomes the same turning coin instead.
- **Tab icon:** the solid mark (copper circle, navy V), Daniel's choice over the brand's rust favicon.
- **For AI tools:** `/index.md` (the page's words as Markdown, linked with rel="alternate") and `/llms.txt`. Same content as the page, nothing hidden.
- **Domain:** www.builtbyvega.com redirects (301) to builtbyvega.com.
- **Lead form:** live. Leads save to D1 `builtbyvega-leads` and email dan@builtbyvega.com; Turnstile secret added Dec 10; first real test lead passed; rate limited to 5 requests per 10 s per IP.
