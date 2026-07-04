# Ideation — Technical PRD: Travel Spotlight

## Domain Architect

### Architectural posture
A monolith, server-rendered, request/response web app — no realtime, no
background jobs, no mobile app. `tier_recommended`'s stack family
(fastapi+htmx) maps directly to "one FastAPI process serves both the search
form and the result fragments," with the entire destination dataset held
in-process (loaded from a bundled JSON/Python module at startup).

### Data shape (high-level)
Small, static, read-only reference data: a list of ~40-60 destination
records, each holding 5 nested "place" records (name, category, description,
tip). No user-generated data, no writes, no persistence layer needed beyond
the bundled dataset file.

### Integration footprint
None. No email, SMS, auth provider, payments, or webhooks. The only "outside
world" the system touches is the user's browser (HTTP) and, on the client
side, the browser Clipboard API (copy) and `window.print()` (print view).

### Latency / scale ceiling
Primary action (submit a place name → see 5 cards) should render in well
under 200ms server-side (in-memory dict lookup, no DB round trip). V1 scale
ceiling matches `tier_recommended`'s target: single instance, low-to-moderate
traffic (order of 10s-100s of requests/day) — a single Uvicorn worker is
more than sufficient.

### Non-obvious constraint
The "not found" path is not an edge case — it's a first-class screen. Given
the dataset only covers ~40-60 destinations, a large share of real-world
inputs will miss. The UX Composer and Dev cluster must treat that fallback
screen with the same care as the success screen, not bolt it on as an
afterthought.

---

## Stack Selector

### Backend
- **Language + framework:** Python 3.12 + FastAPI 0.115
- **Persistence:** none (no DB) — destination dataset lives in a Python
  module (`app/data/destinations.py`) as a list of dicts, loaded into memory
  at process start.
- **Background work:** none.
- **Why:** The dataset is static and small; a DB adds operational surface
  (migrations, connection handling) with zero benefit for read-only reference
  data that changes only when a developer edits the source file.

### Frontend
- **Approach:** HTMX + Jinja2 server-rendered templates (golden fastapi
  stack). The search form posts to a route that returns an HTML fragment
  (the 5 cards or the not-found block), swapped into the page without a full
  reload.
- **Styling:** the bundled FastAPI starter design system (sidebar/topbar/
  card primitives, light+dark). No new styling system introduced.
- **Key pages/components:** `/` (search + results), plus the existing
  starter's `/roadmap` page kept as-is.

### Hosting / deployment
- **Where:** none by default (local run only, per the braindoc's constraints)
  — deployable later as a single Docker container to a Hetzner VPS if the
  operator opts in.
- **Database hosting:** n/a (no DB).
- **CI/CD shape:** none for V1 — a single `uvicorn` process is the whole
  deployment unit.
- **Cost band:** $0 at rest; if deployed, a few dollars/month for the
  smallest VPS tier.

### Auth
- **Mechanism:** none — public, single-user-per-request, stateless tool. No
  login, no sessions.
- **Provider:** n/a.

### Skipped on purpose
- **SQLite/Postgres:** rejected — no mutable or user-specific data exists to
  persist.
- **External place API (Google Places/OpenTripMap):** rejected per SOW —
  adds an API-key dependency and per-request cost the brief explicitly ruled
  out.
- **Next.js/React:** rejected — this is a backend-leaning, form-and-list
  app; HTMX + server templates is a strictly simpler fit and matches the
  golden-stack classifier's `backend` result.

---

## Data Modeler

### Entities

```
**Destination** (in-memory, not DB-backed — defined as a Python dict/dataclass)
- slug: str · canonical lookup key, e.g. "kyoto" · unique
- display_name: str · e.g. "Kyoto, Japan"
- aliases: list[str] · alternate spellings/names that resolve to this slug
- places: list[Place] · exactly 5 entries

**Place** (nested within Destination, not its own table)
- name: str · the place's name
- category: str · one of a small fixed set (Landmark, Museum, Nature,
  Neighborhood, Food & Culture, Religious Site, Viewpoint)
- description: str · 1-3 sentence description
- why_visit: str · one-line tip
```

### Relationships
A Destination has exactly 5 Places, embedded inline (not a separate table/
collection) — there is no independent query need for a Place outside its
parent Destination, so no FK/join is warranted.

### Indices that matter for V1
None — data lives in a Python dict keyed by `slug`, held in memory. The only
"index" is the alias→slug lookup dict built once at startup from each
Destination's `aliases` list (including its own `display_name`, normalized).

### Migration strategy
None (no DB). Schema evolves by editing `app/data/destinations.py` directly;
adding a destination or place is a code change, reviewed like any other.

### Open questions for the customer
- Confirmed via SOW: ambiguous names (Georgia, Paris, Cambridge) resolve to
  the single most globally-recognized interpretation — is that acceptable,
  or should the UI note the interpretation explicitly? (Default: yes, note
  it in the result header, e.g. "Showing results for Paris, France.")
- Should the fixed category list above be exhaustive for V1, or is a
  free-text category acceptable? (Default: fixed list, for consistent
  badge styling.)

---

## API Designer

### Route groups

```
## /  (page)
GET  /                       → search page (empty state)

## /search  (HTMX fragment endpoint)
POST /search                 → returns an HTML fragment: 5 result cards,
                                or the "not found" block
```

No REST resource CRUD exists — this is a single lookup action, not a
resource with list/create/update/delete semantics.

### Request / response shape (key endpoints)

```
POST /search
Content-Type: application/x-www-form-urlencoded
place=Kyoto

→ 200 text/html (HTMX fragment)
<div class="results">
  <!-- resolved destination header + 5 place cards -->
</div>

→ 200 text/html (HTMX fragment, not-found case)
<div class="not-found">
  <!-- friendly message + list of covered destinations -->
</div>
```

### Auth requirements per endpoint
None. Both routes are fully public; V1 is single-user-per-request with no
concept of an account.

### Error shape
Since the frontend is server-rendered HTML (not a JSON API), errors render
as an HTML fragment with a friendly message (e.g. empty input → "Type a
place name to get started."). No JSON error envelope is needed for V1;
unexpected server errors fall back to FastAPI's default 500 page.

### Webhooks (in / out)
None.

---

## UI/UX Composer

### Pages

```
### /
**Purpose:** the entire product — search a place, see 5 recommended spots.
**Primary action:** submit a place name.
**Layout:** hero search box at top (input + "Find places" button), results
area below (initially empty/prompt state), rendered inside the starter's
existing page shell (sidebar/topbar retained from the golden starter).
**Calls:** POST /search (HTMX, swaps the results area).
```

Only one functional page for V1 (plus the starter's existing `/roadmap`,
kept unmodified).

### User flows (golden paths)

```
**Flow: Successful search**
1. User on / → types "Kyoto" into the search box → clicks "Find places"
2. → HTMX POSTs to /search → results area swaps in a header ("Showing
   results for Kyoto, Japan") + 5 place cards
3. → user clicks "Copy as text" → plain-text list copied to clipboard;
   button briefly confirms "Copied!"

**Flow: Uncovered destination**
1. User on / → types "Smallville" → clicks "Find places"
2. → HTMX POSTs to /search → results area swaps in a "not found" message
   plus a list of 6-8 featured destinations that ARE covered
3. → user clicks one of the featured destination chips → re-triggers the
   search flow for that destination

**Flow: Print results**
1. User has a successful result set on screen
2. → clicks "Print / Save PDF" → browser print dialog opens showing a
   print-friendly rendering of the destination header + 5 cards (sidebar/
   chrome hidden via print CSS)
```

### Component inventory
- `SearchBar` — input + submit button, used once on the page.
- `PlaceCard` — name, category badge, description, why-visit tip.
- `ResultsHeader` — resolved destination name + subtitle noting the
  interpretation for ambiguous names.
- `NotFoundPanel` — friendly message + `FeaturedDestinationChip` list.
- `FeaturedDestinationChip` — clickable chip that re-runs the search.
- `CategoryBadge` — small colored tag per category (reused inside PlaceCard).
- `CopyButton` — triggers clipboard write, shows transient confirmation.
- `PrintButton` — triggers `window.print()`.

### Design tokens
Reuses the bundled FastAPI starter's existing design system as-is: its
typography scale, spacing rhythm, and accent color. `CategoryBadge` maps
each of the 7 fixed categories to one of the starter's existing badge/tag
color variants rather than inventing a new palette.

### Empty states + error states
- **Initial load (no search yet):** friendly prompt + 2-3 example
  destination names as clickable suggestions.
- **Empty submit:** inline message "Type a place name to get started" —
  no fragment swap needed, handled client-side or as a fast no-op response.
- **Uncovered destination:** the NotFoundPanel flow above — never a bare
  "no results," always paired with a next step.
- **Unexpected server error:** generic "Something went wrong, try again"
  fragment — the underlying lookup has no external calls, so this should be
  effectively unreachable in practice.

---

## NFR Specialist

### Auth + access
Public, single-user-per-request. No login, no sessions, no MFA — every
visitor gets the same stateless tool.

### Performance budget
- p95 latency for /search: <50ms (in-memory dict lookup + template render).
- Concurrent users V1 must support: order of 10s (portfolio/demo scale).
- Data volume: ~40-60 destinations × 5 places — trivially small, held
  entirely in memory.
- Not optimizing for: high concurrency, caching layers, CDN — unnecessary at
  this scale.

### Security baseline
- Input validation: trim + length-cap the `place` field server-side (e.g.
  max 100 chars) before matching; reject/ignore anything longer with a
  friendly message rather than erroring.
- Secrets handling: none needed — no API keys, no credentials in this build.
- HTTPS: not applicable for local run; if deployed, terminated at the VPS
  reverse proxy (Let's Encrypt), outside this app's concern.
- Specific risk: since input is rendered into HTML fragments, all
  user-supplied text (the raw `place` query echoed back, e.g. in a "no
  results for X" message) MUST go through Jinja2's default autoescaping —
  never mark it `|safe`.

### Privacy
Collects no personal data whatsoever — the only input is a free-text place
name, not tied to any identity, and nothing is persisted or logged beyond
standard access logs.

### Observability
- Logging: plain structured request logs (Uvicorn/FastAPI default access
  log) — sufficient for this scale.
- Error tracking: none for V1 (no Sentry) — not warranted for a
  tier_recommended, zero-external-dependency tool.
- Health endpoint: `/healthz` (already part of the golden starter) returns
  200 OK.
- Metrics: none for V1.

### Error handling philosophy
Every failure path shows the user a plain-language explanation and an
immediate next step (retry, or pick a featured destination) rather than a
raw error or dead end; anything unexpected logs server-side for the
developer but never exposes internals to the user.

### i18n / accessibility
- i18n: hardcoded English for V1 (explicit non-goal per SOW).
- a11y: the search input and buttons must be keyboard-operable and properly
  labeled (the golden starter's form primitives already provide this);
  category badges must not rely on color alone (include the text label).

### Cost-ceiling guardrails
None apply — there is no metered external dependency (no LLM calls, no
place API, no paid storage) in this build, so there is no surprise-bill
vector to guard against.

---

## PRD Synthesizer

### Name
Travel Spotlight

### Elevator pitch
Travel Spotlight turns a place name into an instant, opinionated shortlist:
type "Kyoto" or "Iceland" and get exactly 5 curated places worth visiting,
each with a description and a why-visit tip — no accounts, no external
APIs, no scrolling through blog posts.

### Chosen variant
tier_recommended

### Tech stack (one-line)
FastAPI 0.115 (Python 3.12) · Jinja2 + HTMX (golden starter design system) · no DB (in-memory dataset) · local run / optional single VPS

### Features

- **Destination search** [P0]
  - what: user types a free-text place name and submits it to get recommendations.
  - acceptance: submitting a known destination (exact name or listed alias, case-insensitive) returns exactly 5 place cards; submitting an unrecognized name returns the not-found panel, never a server error.
  - depends on: `Destination`/`Place` dataset · `POST /search` · `/` page

- **Rich result cards** [P0]
  - what: each of the 5 results shows name, category, description, and a why-visit tip.
  - acceptance: every rendered card has all four fields non-empty; category renders as a labeled badge, not color-only.
  - depends on: `Place` entity fields · `PlaceCard` component

- **Alias / case-insensitive matching** [P0]
  - what: common alternate names/spellings (e.g. "NYC", "The Big Apple") resolve to the same destination as the canonical name.
  - acceptance: at least one alias per seeded destination resolves correctly in a test; matching ignores case and leading/trailing whitespace.
  - depends on: `Destination.aliases` · alias→slug lookup built at startup

- **Honest not-found fallback** [P0]
  - what: an unrecognized place name shows a friendly message plus 6-8 featured destinations that ARE covered.
  - acceptance: any input not matching a destination or alias renders the not-found panel (never an empty response or 500); clicking a featured chip re-runs the search successfully.
  - depends on: featured-destinations list · `NotFoundPanel` · `FeaturedDestinationChip` · `POST /search`

- **Copy results as text** [P1]
  - what: a button copies a plain-text rendering of the current 5 results to the clipboard.
  - acceptance: clicking "Copy as text" writes a correctly formatted plain-text list (destination header + 5 name/category/description/tip blocks) to the clipboard and shows a transient "Copied!" confirmation.
  - depends on: client-side Clipboard API · current result DOM

- **Print-friendly view** [P1]
  - what: a button opens the browser print dialog with a clean rendering of the current results (no sidebar/nav chrome).
  - acceptance: triggering print/print-preview shows the destination header and 5 cards without the app's sidebar/topbar, via print-media CSS.
  - depends on: print stylesheet · current result DOM

- **Input validation / empty-state guidance** [P0]
  - what: empty or overly long input is rejected gracefully with inline guidance rather than a server error.
  - acceptance: submitting an empty string shows "Type a place name to get started" without a network round trip erroring; input over 100 chars is trimmed/rejected with a friendly message.
  - depends on: `POST /search` server-side validation

### Data model summary
- **Destination** — a place a user can search for (slug, display name,
  aliases, its 5 places).
- **Place** — one recommended spot within a Destination (name, category,
  description, why-visit tip); embedded in Destination, not a separate table.

### API contract summary
- `GET /` — the search page.
- `POST /search` — the one functional endpoint; returns an HTML fragment
  (results or not-found), consumed via HTMX.

### NFR highlights
- No auth, no accounts, fully public/stateless — do not add login scaffolding.
- p95 <50ms is achievable and expected since there's no DB/network call in
  the request path — keep the lookup in-memory.
- All user-echoed text must remain Jinja2-autoescaped — never `|safe` the
  raw query string.
- No external API keys or paid dependencies anywhere in this build.
- Not-found is a first-class, carefully designed screen, not an
  afterthought.

### Open questions
- Which exact ~40-60 destinations to seed first — default: a broad,
  globally-diverse mix (see dev notes for the seed list) biased toward names
  a casual traveler is likely to type first.
- How ambiguous names (Georgia, Paris, Cambridge) resolve — default:
  single most globally-recognized interpretation, explicitly labeled in the
  results header.
- Whether the featured "not found" list should be static or
  popularity-ranked — default: a fixed curated list for V1 consistency.

### What's NOT in V1 (deliberate)
- No external/live place API — dataset is fully curated at build time.
- No user accounts, saved searches, or history.
- No maps, images, or geolocation.
- No fuzzy/typo-tolerant matching beyond the alias table.
- No multi-language support.
