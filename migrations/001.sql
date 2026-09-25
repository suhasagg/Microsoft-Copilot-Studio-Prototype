CREATE TABLE IF NOT EXISTS action_idempotency(
 tenant_id text NOT NULL,idempotency_key text NOT NULL,status text NOT NULL,result jsonb,
 created_at timestamptz NOT NULL DEFAULT now(),PRIMARY KEY(tenant_id,idempotency_key));
CREATE TABLE IF NOT EXISTS approval(
 id uuid PRIMARY KEY,tenant_id text NOT NULL,thread_id text NOT NULL,action_hash text NOT NULL,
 actor_id text,decision text,expires_at timestamptz,created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE IF NOT EXISTS audit_event(
 id bigserial PRIMARY KEY,tenant_id text NOT NULL,thread_id text,event jsonb NOT NULL,event_hash text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE IF NOT EXISTS outbox(
 id bigserial PRIMARY KEY,topic text NOT NULL,event_key text NOT NULL,payload jsonb NOT NULL,published_at timestamptz,
 created_at timestamptz NOT NULL DEFAULT now());
