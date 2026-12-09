# Cloudflare setup for the lead form

Written Dec 9, 2026 for phase 3 of the rebuild. Do these in the Cloudflare dashboard before anything is uploaded or deployed. Nothing here touches the live page: the site keeps working as it is today.

What the form does: a visitor fills it in, Cloudflare Turnstile checks they are a person, the Worker saves the lead in a D1 database (a small SQL database Cloudflare hosts) and emails it to you.

## What already exists (read from your account on Dec 9)

- Email Routing on builtbyvega.com is on. dan@builtbyvega.com and daniel@builtbyvega.com forward to your Gmail, which is a verified destination address.
- Email sending for the account is "verified only": the Worker can email only verified destination addresses (today, your Gmail). It cannot email dan@builtbyvega.com until builtbyvega.com is onboarded for Email Sending, which Cloudflare's docs say needs the Workers Paid plan.
- No D1 database for the site and no Turnstile widget yet.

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

## 3. Add the Worker's two secrets

Dashboard: **Workers & Pages** > `builtbyvega` > **Settings** > **Variables and Secrets** > **Add**, type **Secret**:

| Name | Value |
|---|---|
| `TURNSTILE_SECRET` | the Turnstile secret key from step 2 |
| `LEAD_TO` | the address that receives leads (see step 4) |

Select **Deploy** to save them. Cloudflare redeploys the site exactly as it is today with the secrets attached; the current page ignores them, so visitors see no change. Secrets carry over to the new code later.

## 4. Choose where lead emails go

Recommended: set `LEAD_TO` to your verified Gmail address. Works on the free plan today, costs nothing, needs no DNS changes. Leads land in the same inbox dan@builtbyvega.com forwards to; the only difference is the email's "To" line shows your Gmail. The address stays a secret, so it never appears in this public repo.

Alternative: set `LEAD_TO` to dan@builtbyvega.com. Before that works, onboard builtbyvega.com under **Email Service** > **Email Sending** (Workers Paid plan, Email Sending is in beta), which adds sending DNS records to the domain.

Either way, emails come from forms@builtbyvega.com, and replying goes straight to the visitor.

## 5. Before launch (we do these, with your go)

- Put the D1 Database ID in `wrangler.jsonc` and run the migration (step 1).
- Replace the Turnstile test site key in `public/index.html` (`TURNSTILE_SITEKEY`) with your real one.
- Upload a preview version, send one real test lead, and check it reaches your inbox and the database.
- Deploy only after your yes.

## Optional

- Cloudflare Web Analytics for the site: needs a site token or the dashboard's automatic setup.
- A rate limiting rule on `/api/lead` (Security > WAF) adds a second guard on top of Turnstile.
