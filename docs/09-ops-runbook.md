# Ops — Travel Spotlight

Scoped intentionally lean: this app has no database, no external API, and no
user data — the operational surface is "one stateless container serving
static-from-memory content." The runbooks below reflect that reality rather
than a generic enterprise template.

## Deployment Planner

### Deployment Overview
A single Python/FastAPI process with an in-memory dataset — no database, no
background jobs, no external service calls. The simplest production path is
the existing `Dockerfile` (already in the golden starter) run as one
container on any host with a free port; a reverse proxy (nginx/Caddy) in
front handles TLS if exposed publicly. Per the SOW/braindoc, this build's
default deploy target is **none** (local run only) — the sections below are
ready for whenever that changes, including the ad-hoc local run currently
serving on port 9999.

### Dockerfile
Already present at `app/Dockerfile` (from the golden starter) — no changes
needed; it already builds this exact app since routes live in `app/main.py`.

### docker-compose.yml
```yaml
# file: docker-compose.yml
services:
  travel-spotlight:
    build: .
    ports:
      - "9999:8000"
    env_file: .env.production
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python3", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/healthz')"]
      interval: 30s
      timeout: 3s
      retries: 3
```
No database service — there is nothing to persist.

### .env.production.example
```bash
# file: .env.production.example
APP_NAME=Travel Spotlight       # Display name shown in the sidebar/topbar. Optional.
APP_TAGLINE=Type a place. Get the 5 best spots.   # Hero subtitle. Optional.
PORT=8000                        # Port uvicorn binds inside the container. Optional (Docker maps externally).
```

### Infrastructure Requirements
- Minimum spec: 1 vCPU / 256MB RAM / 1GB disk — the entire dataset is a few
  hundred KB held in memory; there is no meaningful load profile at this
  scale.
- Ports: inbound 8000 (container) / mapped externally as needed (9999 in
  the current ad-hoc local run). No outbound calls at all — no firewall
  egress rules needed.
- TLS: the app does not terminate TLS itself; if ever exposed beyond
  localhost, put nginx/Caddy in front with Let's Encrypt.
- Backup strategy: none needed — there is no mutable data. The only thing
  worth backing up is the git repository itself (the dataset lives in
  source control).

### Reverse Proxy Config (nginx snippet)
```nginx
server {
    listen 443 ssl http2;
    server_name travel-spotlight.example.com;

    ssl_certificate     /etc/letsencrypt/live/travel-spotlight.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/travel-spotlight.example.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:9999;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Monitoring Designer

### Health Checks
- `GET /healthz` — returns `200 ok` plaintext. No DB/cache/external
  dependency to check, so this is a true liveness signal, not a partial one.
  Recommended check interval: 30s from an uptime monitor.

### Key Metrics to Track
| Metric | Type | Why it matters | Alert threshold |
|--------|------|-----------------|------------------|
| Request rate (`/search`) | counter | Basic usage signal | n/a — informational |
| Not-found rate (`/search` misses) | ratio | Directly measures dataset coverage adequacy (PRD's own KPI) | >50% sustained over a day → revisit dataset coverage |
| p95 latency | gauge | Should stay near-instant (in-memory lookup) | >200ms sustained → investigate (should never happen at this scale) |
| 5xx rate | ratio | Should be ~zero — no DB/network calls to fail | >0% sustained → investigate immediately |
| Process uptime / restart count | counter | Detects crash loops | >2 restarts/hour → investigate |

### Logging Strategy
- Structured or plain-text access logs (Uvicorn's default is sufficient at
  this scale) — no structured JSON pipeline needed for a single-process app
  with no PII.
- Log levels: default INFO for request logs, ERROR for unhandled exceptions.
- Nothing to redact: the only user input (the `place` query string) isn't
  personal data, but avoid logging it verbatim if `/search` is ever hooked
  up to a shared/aggregated log store — treat it as arbitrary free text.
- Retention: 30 days is more than sufficient — there's no compliance driver
  requiring longer.

### SLO Definitions
| SLO | Target | Measurement window |
|-----|--------|---------------------|
| Availability | 99.5% | 30 days |
| P95 latency | ≤ 100ms | 7-day rolling |
| Error rate | < 0.1% | 24-hour rolling |

(Tighter than a typical DB-backed app's SLOs, because there is no I/O in the
request path — anything looser would be hiding a real regression.)

### Alerting Rules
1. `/healthz` fails 3 consecutive checks → **P1** → on-call engineer.
2. 5xx rate > 0% for 5 minutes → **P1** → on-call engineer (should be
   structurally impossible; treat any occurrence as a real bug).
3. Process restart count > 2/hour → **P2** → on-call engineer.
4. Not-found rate > 50% sustained over 24h → **P3** → product owner
   (dataset coverage decision, not an incident).

### Recommended Tooling
Given this is effectively a single-operator project, the simplest adequate
stack is a free-tier uptime monitor (e.g. Better Uptime / UptimeRobot)
pinging `/healthz` every 30s, plus whatever log aggregation the hosting
platform provides by default (VPS: `docker logs`/journald; no need for a
dedicated logging service at this scale).

## Runbook Writer

### Runbook: Application Won't Start
1. Check container/process status: `docker compose ps` (or `ps aux | grep uvicorn` for a bare-metal run).
2. Check logs for the actual error: `docker compose logs travel-spotlight --tail 100` (or the redirected log file for a bare `uvicorn` run, e.g. the current ad-hoc deployment's log).
3. Check environment variables: `APP_NAME`/`APP_TAGLINE`/`PORT` are all optional with safe defaults — a missing/malformed `.env` should never prevent startup. If it does, that's a regression worth a bug report.
4. There is no database to check connectivity for.
5. Escalation: if the process won't start with clean logs and correct env, check for a port conflict (`lsof -i :<port>`) before escalating further.

### Runbook: High Error Rate (5xx)
1. Identify the failing route from access logs — with only two functional
   routes (`/` and `/search`), this narrows fast.
2. Most likely root cause given this stack: a template rendering error from
   malformed Jinja context (e.g. a future code change passing a variable a
   template expects but doesn't receive) — there is no DB pool or external
   API to exhaust or time out.
3. Mitigation: roll back to the previous image (see below) while the root
   cause is fixed; there's no partial-degradation mode to fall back to
   since the app has no external dependencies to shed.
4. Roll back immediately for any 5xx rate above 0% sustained — there is no
   legitimate transient-error scenario in this stack that would justify
   waiting it out.

### Runbook: Database Issues
Not applicable — this application has no database. If a future Phase 1
feature (see `POST_LAUNCH_PHASE1.md`) introduces persistence, this section
must be filled in before that feature ships.

### Rollback Procedure
```bash
# Standard rollback (docker compose)
docker compose pull travel-spotlight:<previous-tag>
docker compose up -d --no-deps travel-spotlight
curl -f http://localhost:9999/healthz   # verify: expect "ok"
```
Verify success via `/healthz` returning `200 ok` and a spot-check `POST
/search` for a known destination (e.g. `place=Kyoto`) returning 5 cards.

### Backup & Restore
No runtime data exists to back up or restore — the entire "database" is the
`app/data/destinations.py` file, which lives in git. Standard git history
is the backup/restore mechanism: `git revert`/`git checkout <sha> --
app/data/destinations.py` to restore a prior dataset version.

### Maintenance Windows
- Maintenance mode: not needed for planned changes to `destinations.py`
  (no migration, no downtime) — a new container can be rolled out directly.
  For infrastructure-level maintenance, a simple nginx `return 503` block
  in front of the app suffices.
- No DB migrations exist to run.
- No caches/sessions exist to clear (fully stateless).
