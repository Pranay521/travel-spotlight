# Travel Spotlight

Type a place — get the 5 best places to visit there. A FastAPI + HTMX app
with a curated, in-memory knowledge base of 45 destinations. No database, no
external place API, no API key — the destination data is authored at build
time.

## Layout
```
app/main.py               FastAPI app — routes, search logic, HTMX endpoints
app/data/destinations.py  Curated 45-destination dataset + matching logic
templates/base.html       Sidebar + topbar + toast shell (every page extends it)
templates/pages/          search · roadmap
templates/partials/       HTMX response fragments (results, not_found, search_prompt)
static/css/app.css        Self-contained design system (light + dark) + Travel Spotlight styles
static/js/htmx.min.js     Vendored HTMX (pinned, no CDN)
tests/                    pytest suite covering the PRD's P0 acceptance criteria
Dockerfile                Portable deploy unit (VPS / Fly)
```

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000   # http://localhost:8000
```

## Run tests
```bash
pip install pytest
pytest
```

## How the search works
`app/data/destinations.py` holds a list of `Destination` dicts (slug, display
name, aliases, exactly 5 `Place`s each). `find_destination(query)` normalizes
the input (trim, lowercase, collapse whitespace) and looks it up against a
dict built from every destination's display name, slug, city-name prefix, and
aliases. No match → the caller renders the honest "not found" panel with
featured alternatives, never a guess.

## Deploy
Built as a Docker image; runs on a Hetzner VPS or Fly. Not deployed by
default — this build's brief called for local-run only.

## Extending
- Add destinations/places by editing `app/data/destinations.py` — see
  `POST_LAUNCH_PHASE1.md` Feature 1 for the coverage-expansion plan.
- Keep `base.html` and the design system — that's the professional baseline.
- Use the existing classes: `.card`, `.btn`, `.badge`, `.field/.input`,
  `.chip`, `.hero-search`, `.place-card`. Don't invent a parallel styling
  system.
