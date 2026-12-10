# Phase 4 audit notes (Dec 9, 2026)

> Written for the earlier light and dark design. The Dec 9 update replaced it with one blue theme and new sections, so notes about the toggle, cream cards, Work and the hero idea box no longer apply. The update's own checks are logged in REBUILD.md. The iPhone checklist below still applies.

Checks run on the `rebuild` branch, served locally. Fixes that touch no brand, copy or structure were applied and are listed in REBUILD.md. Everything below is a note for Daniel: nothing here has been changed in the page.


> Status Dec 10, 2026: the site is live. Conversion note 1 is partly out of date (the Work section was removed in the Dec 9 update and the founder bio is written; case studies and a photo are still open). Conversion note 2 is settled: the thank-you card now says "We'll be in contact soon." AI search notes 3 (sitemap to Google and Bing) and 5 (llms.txt) are done; the monthly check in `docs/ai-visibility-check.md` tracks the rest.

## Scores (Lighthouse 13.7, run locally)

| Run | Performance | Accessibility | Best practices | SEO | LCP | CLS |
| --- | --- | --- | --- | --- | --- | --- |
| Phone, light | 99 | 100 | 100 | 100 | 1.6 s | 0.004 |
| Phone, dark | 100 | 100 | 100 | 100 | 1.5 s | 0.004 |
| Desktop, light | 100 | 100 | 100 | 100 | 0.5 s | 0.008 |
| Desktop, dark | 100 | 100 | 100 | 100 | 0.4 s | 0.008 |

Lab numbers on a local server, not real visitors. Real-visitor numbers only exist after launch (Cloudflare Web Analytics, Search Console).

## Locked items the tools flagged (not changed)

1. Impeccable flags the italic serif headline ("Ideas, activated.") as a common look on AI startup sites. It is the brand's display face and the spec's hero line. Kept.
2. Impeccable flags the oat page color as a common "tasteful" default. It is the brand's chosen `--bg`. Kept.
3. Impeccable bans small labels above headings ("SERVICES" above "What we do.", same for Work and Contact) and section numbers (01, 02, 03). Both are in the spec and the brand one-pager. Kept. Daniel's call if he wants them gone.
4. Lighthouse lists the Google Fonts stylesheet as render blocking (about 0.6 s on a slow phone connection). Self-hosting the fonts would remove that wait but is a change to how the brand fonts load. Kept as is; worth revisiting only if real-visitor numbers are slow.

## Conversion notes (cro skill, audit only)

The site's job is reputation first, leads second, so these are ordered by what builds trust.

1. Proof is the biggest gap. The Work section is three placeholder cards, the bio is a draft and the photo slot is empty. A visitor checking us out finds no finished project yet. Earlier logs list live projects (Southside Drops, R.E.D., My Plan); if Daniel wants them as case studies, each link gets checked live before it goes in, and every result line comes from him.
2. What happens after sending. The thank-you card says "We have your message." A line saying when to expect a reply would remove the main worry after a form. Only Daniel can say what that promise is.
3. The paths to the form are clear: the hero idea box, three "Start with this" links, the menu and the email link. One primary button style throughout. No change suggested.
4. The form asks for little: name, email, need and message are required, business is optional. No change suggested.
5. No measurement yet. Cloudflare Web Analytics (allowed in CLAUDE.md, free, no cookies) would show visits and where they come from; the D1 `leads` table already counts leads. Turning it on needs Daniel's go.

## AI search notes (ai-seo skill, audit only)

1. Cloudflare manages robots.txt for builtbyvega.com, and its AI training setting is "disallow" (checked read only in the Cloudflare account). That likely means Cloudflare adds rules for AI training crawlers on top of our robots.txt, which allows everything. Blocking training while allowing search is a common choice. I could not open the live file from here, so Daniel should open https://builtbyvega.com/robots.txt after launch and confirm search crawlers (for example OAI-SearchBot, PerplexityBot, Claude-SearchBot) are not blocked. Setting: Cloudflare dashboard, builtbyvega.com, Security, Bots (the menu name may differ).
2. (Done Dec 10: description, areas served and services added.) Structured data was minimal: Organization and Person with names and links only. Worth adding once Daniel approves the facts: a one-line description (the hero line), the two cities, his job title, and links to his public profiles (LinkedIn and others he names). AI tools match these across sites to decide who someone is.
3. Search indexes. After launch, submit the sitemap to Google Search Console and Bing Webmaster Tools (Bing feeds ChatGPT search and Copilot), and the home page to Brave (search.brave.com/submit-url).
4. The same description everywhere. LinkedIn, any directory listing and the site should describe Built by Vega in the same words. "We build and run your brand, marketing and customer experience." is the line to repeat.
5. (Done Dec 10, with a Markdown copy of the page at `/index.md`.) Optional, low priority: an `llms.txt` file with a short summary and links. Google says it does not need one; some other AI tools read it.

## Needs Daniel's iPhone

- The metric-matched stand-in fonts (stops the headline nudging a few pixels when fonts load). This build machine has neither Georgia nor Arial, so it was checked with look-alike fonts only.
- Hover no longer sticks after a tap; press feedback on chips and the mode toggle.
- 200% text zoom (Settings, Safari, Page Zoom) still fits on screen.
