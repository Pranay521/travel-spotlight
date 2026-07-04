# Go-Live Checklist — Travel Spotlight

## Infrastructure
- [x] Host provisioned (1 vCPU / 256MB RAM sufficient) — currently running locally on port 9999
- [ ] SSL certificate issued and nginx/Caddy configured (only needed if exposed beyond localhost)
- [ ] DNS A record pointed at server IP (if exposed publicly)
- [x] Firewall: only the app port needs to be open inbound; no outbound egress needed

## Application
- [x] `.env.production` populated (all vars optional; defaults are safe)
- [x] `pip install -r requirements-dev.txt` succeeds; `pytest` → 10/10 passing
- [x] App boots and serves traffic (`uvicorn app.main:app --host 0.0.0.0 --port 9999`, verified live)
- [x] `GET /healthz` returns 200 within 5s

## Database
- [x] N/A — no database in this application

## Monitoring
- [ ] `/healthz` monitored externally (uptime service) — not yet configured for the ad-hoc local deployment
- [ ] Alert rules active (see `docs/09-ops-runbook.md`)
- [x] Logging: default uvicorn access/error logs flowing to the redirected log file

## Handover
- [x] `ops/DEPLOY.md` committed to repo
- [x] `ops/RUNBOOKS.md` committed to repo
- [ ] On-call rotation assigned
- [ ] Product owner sign-off

## Sign-off
| Role | Name | Date |
|------|------|------|
| Tech Lead | | |
| Product Owner | | |
