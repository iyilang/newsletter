-- +miyrate Up
CREATE TABLE subscribers (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  email TEXT NOT NULL,
  email_key TEXT NOT NULL UNIQUE CHECK (email_key = lower(email_key)),
  status TEXT NOT NULL CHECK (status IN ('pending', 'confirmed', 'unsubscribed')),
  confirm_token_hash TEXT,
  confirm_expires_at TIMESTAMPTZ,
  confirm_sent_at TIMESTAMPTZ,
  confirmed_at TIMESTAMPTZ,
  unsubscribe_token TEXT NOT NULL UNIQUE,
  unsubscribed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE UNIQUE INDEX subscribers_confirm_token_hash ON subscribers (confirm_token_hash) WHERE confirm_token_hash IS NOT NULL;
-- One row per mail sent. The id is the attempt the Idempotency-Key names.
CREATE TABLE attempts (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  kind TEXT NOT NULL,
  key TEXT NOT NULL,
  at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX attempts_kind_key_at ON attempts (kind, key, at);
CREATE TABLE settings (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

-- +miyrate Down
DROP TABLE settings;
DROP TABLE attempts;
DROP TABLE subscribers;
