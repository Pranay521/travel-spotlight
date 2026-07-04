# Runbooks — Travel Spotlight

## Application Won't Start
1. `docker compose ps` — check container status.
2. `docker compose logs travel-spotlight --tail 100` — check the actual error.
3. Confirm `.env.production` values — all are optional with safe defaults; a missing/malformed env should never block startup.
4. No database to check.
5. If logs are clean and env is correct, check for a port conflict: `lsof -i :9999`.

## High Error Rate (5xx)
1. Only two functional routes exist (`/`, `/search`) — identify which from access logs.
2. Most likely cause: a template-context mismatch introduced by a code change (no DB pool/external API exists to exhaust).
3. Roll back immediately (see below) while investigating — there's no legitimate transient-error case in this stack.

## Database Issues
Not applicable — no database exists. Fill this in before shipping any Phase 1 feature that adds persistence (see `POST_LAUNCH_PHASE1.md`).

## Rollback Procedure
```bash
docker compose pull travel-spotlight:<previous-tag>
docker compose up -d --no-deps travel-spotlight
curl -f http://localhost:9999/healthz   # expect "ok"
```
Also spot-check `POST /search` with `place=Kyoto` returns 5 cards.

## Backup & Restore
No runtime data. Restore the dataset from git: `git checkout <sha> -- app/data/destinations.py`.

## Maintenance Window Procedure
- No maintenance mode needed for dataset edits — no migration, no downtime.
- No DB migrations exist.
- No caches/sessions to clear (fully stateless).
