# Travel Spotlight — Post-Launch Phase 1 Roadmap

## What shipped in V0

- **Destination search** — `POST /search` resolves free-text place names (case-insensitive, whitespace-tolerant, alias-aware) against a curated 45-destination dataset (`app/data/destinations.py`) and returns exactly 5 rich place cards.
- **Rich result cards** — each card shows name, category badge, description, and a "why visit" tip (`templates/partials/results.html`).
- **Honest not-found fallback** — unrecognized places render a friendly message plus 8 featured, clickable destination chips (`templates/partials/not_found.html`) instead of an error or dead end.
- **Copy-as-text & print-friendly view** — a hidden plain-text rendering (`#copy-source`) backs a one-click clipboard copy, and a dedicated print stylesheet hides all chrome for a clean printed/PDF result.
- **Input validation** — empty and over-length queries get inline, friendly guidance rather than a server error.

## What's deferred to Phase 1

V0 is a fast, honest, zero-dependency shortlist tool for a curated set of well-known destinations; Phase 1 grows coverage and polish without introducing the external API dependency the brief explicitly avoided.

#### Feature 1 — Expand destination coverage to 100+

**Why:** The single biggest lever on user-perceived quality is the "not found" rate — every destination added directly reduces it. 45 destinations is a solid V0 floor, not a ceiling.

**Acceptance criteria:**
- At least 55 new destinations added to `DESTINATIONS` in `app/data/destinations.py`, each with exactly 5 places (name, category, description, why_visit).
- No duplicate slugs or alias collisions (reuse the existing sanity-check pattern: build the alias lookup and assert no two destinations claim the same normalized key).
- Category values stay within the existing fixed set (Landmark, Museum, Nature, Neighborhood, Food & Culture, Religious Site, Viewpoint).

**Implementation notes:**
- Touch only `app/data/destinations.py` — no route or template changes needed.
- Prioritize destinations most likely to be typed by a casual traveler (major cities/countries not yet covered) over obscure long-tail places.

**Complexity:** M

**Depends on:** none

---

#### Feature 2 — Typo-tolerant fuzzy matching

**Why:** Right now "Kyotoo" or "Barclona" miss entirely and hit the not-found panel, even though the user's intent is obvious.

**Acceptance criteria:**
- A query within a small edit-distance (e.g. Levenshtein ≤2) of a known destination name or alias resolves to that destination.
- Exact/alias matches still take priority over fuzzy matches (no regression to existing exact-match tests in `tests/test_search.py`).
- Ambiguous fuzzy matches (multiple destinations within threshold) fall back to the not-found panel rather than guessing.

**Implementation notes:**
- Extend `find_destination()` in `app/data/destinations.py`; stdlib `difflib.get_close_matches` is sufficient, no new dependency needed.
- Add fuzzy-match test cases to `tests/test_search.py`.

**Complexity:** S

**Depends on:** none

---

#### Feature 3 — Ambiguous-name disambiguation UI

**Why:** As coverage grows (Feature 1), name collisions become more likely (e.g. a future "Georgia" the country vs. a US city). Right now the SOW's default is "resolve to the most globally-recognized interpretation," but that stops scaling gracefully past a handful of destinations.

**Acceptance criteria:**
- When a query matches multiple destinations, the not-found-style panel instead shows a small "did you mean" choice between the candidates.
- Clicking a candidate re-runs the search for that specific destination.
- Existing single-match queries are unaffected (no behavior change for the current 45 destinations, which have no collisions).

**Implementation notes:**
- Requires `find_destination()` to optionally return multiple candidates; `main.py`'s `/search` handler needs a new branch.
- New partial: `templates/partials/disambiguate.html`.

**Complexity:** M

**Depends on:** Feature 1 (mostly relevant once collisions actually exist)

---

#### Feature 4 — Shareable result URL

**Why:** Copy-as-text and print cover "take it with you"; a shareable link (`/?place=kyoto`) covers "send it to someone" without them retyping the query.

**Acceptance criteria:**
- `GET /?place=<slug-or-name>` pre-populates the search box and renders that destination's results on page load.
- Sharing the resulting URL reproduces the same 5 cards for the recipient.
- Invalid/unknown `place` query params degrade to the normal empty search state, not an error.

**Implementation notes:**
- Extend the `search_page` GET route in `app/main.py` to accept an optional `place` query param and pre-render `partials/results.html` server-side.
- Update `templates/pages/search.html` to reflect the pre-filled input value.

**Complexity:** S

**Depends on:** none

---

#### Feature 5 — "Surprise me" random destination

**Why:** Gives first-time visitors something to click besides the 4 example chips, especially useful for demoing the breadth of the dataset.

**Acceptance criteria:**
- A "Surprise me" button triggers a search for a randomly chosen destination from the full 45+ dataset (not just the 8 featured ones).
- Repeated clicks can revisit the same destination (no forced non-repeat logic needed for V1 of this feature).

**Implementation notes:**
- New `GET/POST /surprise` route in `app/main.py` using `random.choice(DESTINATIONS)`, reusing `partials/results.html`.
- Add a button next to the existing example chips in `templates/pages/search.html`.

**Complexity:** S

**Depends on:** none

---

#### Feature 6 — Category filter on results

**Why:** Once destinations sometimes have more than 5 notable places (see Feature 8), letting users filter by category (e.g. "just show me Nature") becomes valuable.

**Acceptance criteria:**
- Result view includes category filter chips; clicking one shows only matching cards client-side (no new request needed).
- "All" is the default/reset state showing all 5 (or more) cards.

**Implementation notes:**
- Pure HTMX/CSS or a small vanilla-JS toggle in `templates/partials/results.html` — no backend change required if still capped at 5 places.
- Becomes more valuable once paired with Feature 8.

**Complexity:** S

**Depends on:** none (more valuable after Feature 8)

---

#### Feature 7 — Basic usage analytics (privacy-preserving)

**Why:** The PRD's Impact Quantifier flagged "hit rate" and "top missed queries" as the key post-launch metrics, but V0 has no logging beyond default access logs.

**Acceptance criteria:**
- Every `/search` request logs (server-side only, structured) the normalized query and whether it hit/missed — no PII, no client identifiers.
- A simple script or admin route can summarize top missed queries from the log.

**Implementation notes:**
- Use Python's `logging` module with a structured formatter; write to stdout (works with any hosting's log aggregation).
- Do not log full request metadata — just query text and hit/miss, per the NFR Specialist's privacy stance.

**Complexity:** S

**Depends on:** none

---

#### Feature 8 — More than 5 places per destination (curated "deep list")

**Why:** For major cities like Tokyo or Paris, 5 places barely scratches the surface. Storing 10-15 per destination and always surfacing the "top 5" (with a "show more" expansion) adds depth without breaking the core promise.

**Acceptance criteria:**
- Each destination can optionally define more than 5 places; the UI still shows exactly 5 by default.
- A "Show 5 more" action reveals additional cards without a new page load.
- Destinations with only 5 places (the current default) show no "show more" control.

**Implementation notes:**
- Extend the `Destination`/`Place` schema in `app/data/destinations.py` (places list can exceed 5; slice `[:5]` for the default render).
- Update `templates/partials/results.html` to conditionally show a "Show more" button.

**Complexity:** M

**Depends on:** Feature 1 (dataset expansion work naturally overlaps)

---

#### Feature 9 — Dark/light theme toggle

**Why:** The design system already ships light+dark via `prefers-color-scheme`, but there's no manual override for users whose OS setting doesn't match their preference in-browser.

**Acceptance criteria:**
- A toggle in the topbar switches between light/dark regardless of OS setting.
- Preference persists across page loads (e.g. `localStorage`).

**Implementation notes:**
- Add a `data-theme` attribute toggle on `<html>` plus corresponding CSS overrides in `static/css/app.css` (the existing dark-mode rules are all under `@media (prefers-color-scheme: dark)` — will need mirroring under an explicit selector).

**Complexity:** S

**Depends on:** none

---

#### Feature 10 — Basic rate limiting on /search

**Why:** Even with no external API cost, an unthrottled public POST endpoint is a mild abuse/scraping surface as the dataset grows in perceived value.

**Acceptance criteria:**
- Repeated rapid requests from the same client IP beyond a generous threshold (e.g. 60/minute) get a friendly 429 response, not a crash.
- Normal interactive use (a human clicking searches) is never affected.

**Implementation notes:**
- A small in-memory token-bucket keyed by client IP is sufficient at this scale — no Redis/external store needed.
- Document the threshold in `docs/09-ops-runbook.md` once added.

**Complexity:** S

**Depends on:** none

---

## Beyond Phase 1

- A real external place-API integration (tier_hardened from the SOW) if usage and budget ever justify near-total place coverage.
- User accounts / saved trip lists — a genuine product decision, not an auto-implementable feature, since it changes the app's entire non-goal stance on statelessness.
- Multi-language support — needs a translation strategy decision from the customer, not just an engineering task.
- Maps/images/geolocation — a different, larger product surface requiring a real design pass.

## How to continue building

Each feature above is filed as a GitHub issue with `@claude`. The Claude Code Action will pick them up and open PRs.

To request a feature manually, comment `@claude implement Feature N` on this repo, or open a new issue starting with `@claude`.

To pause the autonomous work, remove the `claude-task` label from open issues.
