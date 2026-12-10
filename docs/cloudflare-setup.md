# Cloudflare setup for the lead form

Written Dec 9, 2026 for phase 3 of the rebuild. Do these in the Cloudflare dashboard before anything is uploaded or deployed. Nothing here touches the live page: the site keeps working as it is today.

What the form does: a visitor fills it in, Cloudflare Turnstile checks they are a person, the Worker saves the lead in a D1 database (a small SQL database Cloudflare hosts) and emails it to you.

## Where things stand (updated Dec 10, 2026)

- dan@builtbyvega.com is a Google Workspace inbox (MX records point to Google). It is also verified as a Cloudflare Email Routing destination address, which is what lets the Worker email it.
- The recipient is set in `wrangler.jsonc` (`LEAD_TO`, and the email binding is locked to that one address). It is not a secret, since the address is shown on the site.
- Workers Builds is connected to the GitHub repo. A push to `main` deploys to production automatically; a push to any other branch uploads a preview version that is not live.
- The new site is live since Dec 10, 2026 (01:30 UTC). Steps 1 to 4 below are done: the D1 `leads` table exists, the Turnstile widget covers builtbyvega.com and vegajunkmail.workers.dev, `TURNSTILE_SECRET` is set for Production and Previews, and a real test lead was saved and emailed.

## 1. Create the D1 database

1. Dashboard: **Storage & Databases** > **D1** > **Create database**.
2. Name: `builtbyvega-leads`. Location: leave automatic.
3. Copy the **Database ID** and send it to us. It is an identifier, not a password, so chat is fine.

We then put the ID in `wrangler.jsonc` and create the `leads` table with:

```bash
npx wrangler d1 migrations apply builtbyvega-leads --remote
```

## 2. Create the Turnstile widget

1. Dashboard: **Turnstile** > **Add widget**.
2. Widget name: `builtbyvega.com contact form`.
3. Hostnames: `builtbyvega.com`. Also add `vegajunkmail.workers.dev` so preview links can pass the check. We are not certain Turnstile covers every preview subdomain under it; the first preview will tell us.
4. Widget mode: **Managed**.
5. Copy the **Site key** and send it to us. It is public by design and goes into the page.
6. Keep the **Secret key** private. It goes in step 3, never in chat.

## 3. Add the Turnstile secret (after the new code is uploaded)

Done Dec 10, right after launch. Kept here in case the key is ever rotated. The dashboard could not hold runtime secrets while the live site was static files only, which is why this waited until after the deploy.

Dashboard: **Workers & Pages** > `builtbyvega` > **Settings** > **Runtime variables and secrets** > **Add variable**. In the form: check Production and Previews, Key `TURNSTILE_SECRET`, Value the Turnstile secret key from step 2, Secret checked, then **Add variable and deploy**. Secrets survive later deploys from GitHub.

Until it is added, the form politely refuses submissions ("The spam check did not pass"). Nothing else breaks.

Note: a variable added under **Builds** > **Variables and secrets** only exists while Cloudflare builds the site. The running form never sees it.

## 4. Where lead emails go

Settled: dan@builtbyvega.com. Nothing to do.

## 5. Before launch

All done Dec 10: D1 ID and `leads` table, real Turnstile site key in the page, preview checked, deploy on Daniel's yes, `TURNSTILE_SECRET` added, one real test lead end to end.

## Optional

- Cloudflare Web Analytics for the site: needs a site token or the dashboard's automatic setup.
- Done Dec 10: rate limiting rule "Lead form rate limit" on `/api/lead` (5 requests per 10 s per IP, then blocked 10 s), Web Analytics (on since April), and a 301 redirect from www to builtbyvega.com.
