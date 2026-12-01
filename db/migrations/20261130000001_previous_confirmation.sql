-- +miyrate Up
ALTER TABLE subscribers ADD COLUMN previous_confirm_token_hash TEXT;
ALTER TABLE subscribers ADD COLUMN previous_confirm_expires_at TIMESTAMPTZ;
CREATE UNIQUE INDEX subscribers_previous_confirm_token_hash ON subscribers (previous_confirm_token_hash) WHERE previous_confirm_token_hash IS NOT NULL;

-- +miyrate Down
DROP INDEX subscribers_previous_confirm_token_hash;
ALTER TABLE subscribers DROP COLUMN previous_confirm_expires_at;
ALTER TABLE subscribers DROP COLUMN previous_confirm_token_hash;
