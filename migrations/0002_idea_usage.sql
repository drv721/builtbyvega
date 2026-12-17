-- Daily count of AI first takes from /api/idea (src/idea.js). The hard cap compares against IDEA_DAILY_LIMIT.
-- One row per UTC day. Stores no idea text and nothing about the visitor.
CREATE TABLE IF NOT EXISTS idea_usage (
  day   TEXT PRIMARY KEY,
  calls INTEGER NOT NULL DEFAULT 0
);
