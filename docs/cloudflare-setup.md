# Cloudflare setup for the lead form

Written Dec 9, 2026 for phase 3 of the rebuild. Do these in the Cloudflare dashboard before anything is uploaded or deployed. Nothing here touches the live page: the site keeps working as it is today.

What the form does: a visitor fills it in, Cloudflare Turnstile checks they are a person, the Worker saves the lead in a D1 database (a small SQL database Cloudflare hosts) and emails it to you.

## Where things stand (updated Dec 9, 2026)

- dan@builtbyvega.com is a Google Workspace inbox (MX records point to Google). It is also verified as a Cloudflare Email Routing destination address, which is what lets the Worker email it.
- The recipient is set in `wrangler.jsonc` (`LEAD_TO`, and the email binding is locked to that one address). It is not a secret, since the address is shown on the site.
- Workers Builds is connected to the GitHub repo. A push to `main` deploys to production automatically; a push to any other branch uploads a preview version that is not live.
- The live site is still the August page, deployed Aug 10, 2026.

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

The dashboard cannot hold runtime secrets for a Worker that is only static files, which is what the live site is today. So this step waits until the new code is deployed. Then:

Dashboard: **Workers & Pages** > `builtbyvega` > **Settings** > **Variables and secrets** (the top section, not the one under Builds) > **Add**. Type **Secret**, name `TURNSTILE_SECRET`, value the Turnstile secret key from step 2. Then **Deploy**.

Until it is added, the form politely refuses submissions ("The spam check did not pass"). Nothing else breaks.

Note: a variable added under **Builds** > **Variables and secrets** only exists while Cloudflare builds the site. The running form never sees it.

## 4. Where lead emails go

Settled: dan@builtbyvega.com. Nothing to do.

## 5. Before launch (we do these, with your go)

- Put the D1 Database ID in `wrangler.jsonc` and run the migration (step 1).
- After the deploy, Daniel adds `TURNSTILE_SECRET` (step 3), then we send one real test lead.
- Replace the Turnstile test site key in `public/index.html` (`TURNSTILE_SITEKEY`) with your real one.
- Check the preview version Cloudflare builds from the branch.
- Deploy only after your yes.

## Optional

- Cloudflare Web Analytics for the site: needs a site token or the dashboard's automatic setup.
- A rate limiting rule on `/api/lead` (Security > WAF) adds a second guard on top of Turnstile.
