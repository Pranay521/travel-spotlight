# Deployment & Operations Guide — Travel Spotlight

## Quick Deploy (Docker Compose)
1. `git clone <repo-url> && cd travel-spotlight/app`
2. `cp .env.production.example .env.production` and adjust if desired (all vars are optional).
3. `docker compose build`
4. `docker compose up -d`
5. `curl -f http://localhost:9999/healthz` → expect `ok`
6. Put nginx/Caddy in front for TLS if exposing beyond localhost (see `docs/09-ops-runbook.md` for a sample nginx block).
7. Point an uptime monitor at `/healthz`.

## Environment Variables
| Variable | Required | Default | Purpose |
|----------|----------|---------|---------|
| `APP_NAME` | No | `Acme Console` | Sidebar/topbar display name |
| `APP_TAGLINE` | No | generic tagline | Hero subtitle text |
| `PORT` | No | `8000` | Internal port uvicorn binds to |

## Infrastructure Requirements
- 1 vCPU / 256MB RAM / 1GB disk is more than sufficient — no DB, no external calls.
- Inbound: the app's port only (mapped to 9999 in this deployment). No outbound egress needed.
- TLS terminates at a reverse proxy, not in the app itself.
- No backup strategy needed beyond normal git history (the dataset is source-controlled).

## Health Checks & Monitoring
- `GET /healthz` → `200 ok`, checked every 30s by an uptime monitor.
- Track: request rate, not-found rate (dataset coverage signal), p95 latency, 5xx rate, restart count.
- Full detail in `docs/09-ops-runbook.md`.

## SLO Targets
- Availability: 99.5% / 30 days
- P95 latency: ≤100ms / 7-day rolling
- Error rate: <0.1% / 24-hour rolling

## Rollback
```bash
docker compose pull travel-spotlight:<previous-tag>
docker compose up -d --no-deps travel-spotlight
curl -f http://localhost:9999/healthz
```

## Backup & Restore
No runtime data exists. The dataset (`app/data/destinations.py`) is restored via git: `git checkout <sha> -- app/data/destinations.py`.
