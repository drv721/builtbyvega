-- Leads from the builtbyvega.com contact form.
-- No IP address is stored; country comes from Cloudflare's request data.
CREATE TABLE IF NOT EXISTS leads (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at   TEXT    NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
  name         TEXT    NOT NULL,
  email        TEXT    NOT NULL,
  business     TEXT,
  need         TEXT    NOT NULL,
  message      TEXT    NOT NULL,
  country      TEXT,
  email_status TEXT    NOT NULL DEFAULT 'pending', -- pending | sent | failed
  email_error  TEXT
);
CREATE INDEX IF NOT EXISTS leads_created_at ON leads (created_at);
