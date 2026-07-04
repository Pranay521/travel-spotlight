# Intent — Statement of Work: Travel Spotlight

## Domain Analyst

### Domain
Curated travel discovery / trip-planning shortlist tool (single-purpose, no
booking).

### Dynamics
- Travel research is front-loaded: users search a destination once or twice
  while planning, not repeatedly — this is a "quick lookup" tool, not a daily
  habit app.
- Quality bar is "confident local-friend recommendation," not exhaustive
  listicle — 5 curated picks beat 50 unranked ones.
- Destination names are ambiguous and multi-granular (city, region, country,
  neighborhood) and often have aliases, misspellings, or shared names (Georgia
  the country vs. Georgia the US state; Paris, France vs. Paris, Texas).
- Users expect an answer in seconds — no signup, no loading spinners for
  external APIs.

### Constraints
- No regulatory constraints (no PII, no payments, no bookings).
- Content-accuracy constraint: recommendations are static/curated at build
  time, not live — the product must not imply real-time accuracy (hours,
  prices, closures).
- Economic constraint: zero ongoing API cost is a stated goal (no per-request
  LLM or place-API billing).

### What downstream personas should pay attention to
The core tension is **coverage vs. honesty**: a curated, build-time dataset
can only cover a finite list of destinations well. Scope must draw a hard line
around "how many destinations, how deep" and Longevity/Dependency personas
should treat "someone searches an uncovered place" as the primary failure
mode to design for, not an edge case.

---

## Scope Architect

### Executive summary
A single-page web app: user types a place name, server matches it against a
curated dataset of popular destinations, and returns exactly 5 rich
recommendation cards. If the place isn't covered, the app says so honestly
and suggests covered alternatives. Results can be copied as text or printed.

### In scope (V1)
- Single search box + submit, server-rendered results (HTMX partial swap, no
  full page reload).
- Curated dataset covering ~40–60 well-known destinations (mix of cities,
  countries, and regions), each with exactly 5 hand-curated places.
- Each result card shows: name, category tag, 1–3 sentence description, and a
  one-line "why visit" tip.
- Case-insensitive matching plus a small alias/synonym table (e.g. "NYC" →
  "New York City", "The Big Apple" → "New York City").
- Explicit "not found" state listing 5–8 destinations that *are* covered, so
  the user isn't stuck.
- "Copy as text" (client-side clipboard write of a plain-text rendering of the
  5 results) and a print-friendly view (browser print dialog / save-as-PDF)
  of the current result set.
- Basic input validation (empty input, absurdly long input) with a friendly
  inline message.

### Out of scope (V1, deliberate)
- Live/external place APIs — would add cost, latency, and an API-key
  dependency the brief explicitly rejects.
- User accounts, saved searches, or history — adds state/DB complexity for a
  stateless single-query tool.
- Maps, images, geolocation, "near me" — visual/location features are a
  different (larger) product.
- Fuzzy/typo-tolerant search beyond a small alias table — full fuzzy search
  (e.g. Levenshtein-based) is a nice-to-have, not core to the shortlist value.
- Multi-language input/output — English-only for V1.
- Disambiguation UI for genuinely ambiguous names (e.g. "Georgia") — V1
  resolves via a documented default (most-searched interpretation) rather than
  an interactive picker, to keep the flow single-step.

### Why these boundaries
The Domain Analyst's core tension — coverage vs. honesty — drives the split:
V1 invests entirely in making a *finite, curated* set of destinations feel
excellent (rich cards, honest fallback) rather than spreading effort thin
trying to half-cover the whole world via live APIs or fuzzy matching. This
keeps ops complexity and cost at zero while still shipping a genuinely useful
tool for the destinations it does cover.

---

## Impact Quantifier

### Who benefits
- **Primary — casual trip planners**: get a fast, opinionated 5-place
  shortlist · notice they skip 15+ minutes of blog-scrolling for well-known
  destinations.
- **Secondary — the person they're traveling with**: receives a
  copy-pasted/shared list instead of five separate links.

### Magnitude estimate
For a covered destination, this likely saves 10–20 minutes versus manual
research (skimming 2-3 "best things to do in X" articles and cross-referencing).
Needs validation: no usage data exists yet since this is a new build.

### Evidence we have
The brief itself states the goal is a fast, opinionated shortlist ("instead
of scrolling ten blog posts") — this is the stated user pain point, not yet
independently measured.

### Evidence we'd need
- Which destinations users actually search for first (to prioritize dataset
  coverage) — track via server logs of raw query strings, including misses.
- Whether users actually use copy/print (validates that feature's inclusion)
  vs. just reading on-screen.

### Measurement plan (post-launch)
1. Hit rate: % of searches that resolve to a covered destination vs. the
   "not found" fallback.
2. Top 20 missed queries (raw text) — drives the next dataset-expansion pass.
3. Copy/print action usage as a % of successful searches.

---

## Longevity Critic

### 3-year outlook
Trip-planning discovery tools are a mature, crowded space (Lonely Planet,
TripAdvisor, Google, and now general-purpose LLM chat). In 3 years, most
casual travelers will likely default to asking a general LLM assistant this
exact question directly. This tool's niche is being *faster and more
opinionated* than a general chat interface for a known set of destinations,
not competing on breadth.

### Defensibility
Low. There is no proprietary data, no network effect, and no technical
moat — a general-purpose LLM with a well-crafted prompt produces comparable
output on demand. This is honestly a portfolio/utility project, not a
defensible product, and should be scoped and evaluated as such.

### Market drift risks
- **Fast (≤12mo)**: general LLM chat assistants (already ubiquitous) answer
  this exact question conversationally, eroding the reason to visit a
  separate site.
- **Fast (≤12mo)**: curated content goes stale (new attractions open, others
  close) faster than a static build-time dataset gets refreshed.
- **Slow (3yr+)**: travel APIs/aggregators could commoditize "top 5 places"
  data entirely, making curation itself low-value.

### Kill criteria
1. If the "not found" fallback rate exceeds ~50% of searches after adding the
   initial 40–60 destinations, the coverage model isn't matching real demand
   — rescope the dataset strategy before investing further.
2. If, after launch, usage stays near zero for 4+ weeks with no distribution
   effort, treat it as a shelved portfolio piece rather than sinking more time
   in.

### Verdict
**Yellow** — ship as scoped for what it honestly is (a fast, well-crafted
utility/demo with a finite curated dataset), but don't invest in it as if it
has a defensible long-term moat; the value is in the craft and speed, not
uniqueness.

---

## Dependency Mapper

### Data dependencies
The entire dataset is authored at build time from the model's own knowledge —
no external data source, no data-owner, no consent/licensing issue. Risk:
accuracy is only as good as that knowledge and will not self-update.

### Partner / vendor dependencies
None for V1 (explicitly no external place API). If a future version adds a
live API (Google Places, OpenTripMap), that introduces a paid vendor
dependency and an outage/rate-limit risk — deferred, not a V1 concern.

### Regulatory / compliance
None applicable — no PII collected, no accounts, no payments, no
age-restricted content.

### Distribution dependencies
None built-in — this is a standalone tool with no app-store or embed-partner
dependency. Distribution (how people find it) is entirely the operator's
responsibility post-launch; not a technical blocker.

### Critical path callouts
1. **Dataset authoring time** is the actual critical path — quality and
   breadth of the 40–60 curated destinations directly determines whether the
   "not found" rate stays low enough to be useful.
2. **Ambiguous-name handling** (Georgia, Paris, Cambridge) could produce
   visibly wrong results if not deliberately resolved; low effort to fix, high
   embarrassment cost if missed.

---

## Variant Designer

### Variant 1: Lean (tier_lean)

**Budget band (USD):** $0 (self-built via this skill, no paid API)
**Engineer-weeks:** 0.5
**Ops complexity:** low
**Recommended stack family:** fastapi+static-json (in-memory dataset, no DB)
**Target scale:** single-instance, low traffic (portfolio/demo scale)

**Tradeoffs:**
- Fastest to ship; zero moving parts beyond the app process.
- Dataset limited to ~20-30 destinations — "not found" will be common.
- No alias table — literal-name matches only, more embarrassing misses.
- No print/copy polish — plain text dump only.

**Kill criteria:**
- If the intended audience needs >30 destinations covered on day one, Lean's
  coverage will feel thin immediately.

### Variant 2: Recommended (tier_recommended)

**Budget band (USD):** $0 (self-built)
**Engineer-weeks:** 1
**Ops complexity:** low
**Recommended stack family:** fastapi+htmx, in-memory JSON dataset
**Target scale:** single-instance, low-to-moderate traffic

**Tradeoffs:**
- 40–60 curated destinations with alias table covers the large majority of
  casual "top destination" searches.
- Full card detail (category + why-visit tip) makes results feel authored,
  not generic.
- Honest, helpful "not found" fallback keeps failure mode non-embarrassing.
- Copy-as-text and print view included as scoped.
- Still no live data — staleness risk accepted as a known tradeoff.

**Kill criteria:**
- If "not found" rate stays above ~50% after real usage, the dataset
  strategy needs rethinking (this variant assumes the curated list matches
  actual demand reasonably well).

### Variant 3: Hardened (tier_hardened)

**Budget band (USD):** $50–150/mo (place-API costs) + engineering time
**Engineer-weeks:** 3–4
**Ops complexity:** medium
**Recommended stack family:** fastapi + external place API + cache layer
**Target scale:** hundreds of destinations, moderate concurrent traffic

**Tradeoffs:**
- Near-total coverage of real-world place names via live API fallback.
- Requires API key management, rate-limit handling, and a caching layer to
  control cost.
- Content quality per place may be thinner/more generic than hand-curated
  cards unless paired with an LLM-generation step per query (adds latency and
  per-request cost).
- Introduces the exact vendor/API-key dependency the brief asked to avoid.

**Kill criteria:**
- If budget for ongoing API cost isn't approved, this variant isn't viable —
  fall back to Recommended.

### Recommended variant: tier_recommended

Matches the brief's explicit "no API key" constraint while giving enough
dataset depth (40–60 destinations, full cards, honest fallback) to feel like
a real, useful tool rather than a thin demo.

### Open questions / risks
- Which ~40–60 destinations to prioritize first — default plan: a broad mix
  of globally popular cities/countries/regions across continents, biased
  toward names a casual traveler is likely to type.
- How to resolve genuinely ambiguous names (Georgia, Paris) — default plan:
  resolve to the single most globally-searched interpretation and note the
  choice in the UI copy (e.g. "Showing results for Paris, France").
- Whether "not found" suggestions should be random, alphabetical, or
  popularity-ranked — default plan: a fixed, curated "featured destinations"
  list shown consistently.
