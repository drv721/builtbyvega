# Built by Vega (builtbyvega.com)

Portfolio and lead site for Built by Vega. Live at https://builtbyvega.com since Dec 10, 2026.

**Stack:** Cloudflare Worker `builtbyvega` (Wrangler), static single-file HTML in `public/`, no build step.
**Docs:** `docs/rebuild-spec.md` (scope and copy), `DESIGN.md` (design system), `CLAUDE.md` (build conventions), `REBUILD.md` (decision log). `brand/` holds the master brand files.

## Structure

Only `public/` is served. Docs and brand masters at the repo root are not public.

## Run locally

```bash
python3 -m http.server 8787 --directory public
```

Then open http://127.0.0.1:8787/

## Deploy

Needs Daniel's explicit go. Workers Builds deploys every push to `main` to production; other branches upload preview versions. Config lives in `wrangler.jsonc` (assets from `./public`). Cloudflare setup and status: `docs/cloudflare-setup.md`.
