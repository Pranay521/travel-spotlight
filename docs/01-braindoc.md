# Braindoc — Travel Spotlight

## The idea, in one line

A user types the name of a place (a city, region, or country); the app returns
the 5 best places to visit there, each as a rich card with a description,
category, and a short "why visit" tip.

## Who it's for

- Casual travelers doing early-stage trip research who want a fast, opinionated
  shortlist instead of scrolling ten blog posts.
- Anyone who wants a quick, shareable list to drop into a group chat or notes
  app before a trip.

## What it does

1. User types a place name into a single search box (e.g. "Kyoto", "Iceland",
   "New York City").
2. App matches the input against a curated knowledge base of destinations and
   returns exactly 5 recommended places for that destination.
3. Each result renders as a full card: name, category (Museum / Nature /
   Landmark / Neighborhood / Food & Culture / etc.), a 1–3 sentence
   description, and a short "why visit" tip.
4. Results are shareable/printable: a "Copy as text" action puts a
   plain-text version of the 5-place list on the clipboard, and a "Print /
   Save PDF" action opens a clean, print-friendly view of the same list.

## Must-have features

- Free-text place search box, single primary action ("Find places").
- Exactly 5 results per successful search, each a full card (description +
  category + why-visit tip).
- Graceful "not found" state: if the place isn't in the knowledge base, say so
  plainly and suggest a handful of destinations that *are* covered, rather than
  failing silently or fabricating low-confidence content.
- Copy-as-text and print-friendly views of the current result set.
- Fast: results render from an in-memory/static dataset, no network round trip
  to a third-party API.

## Explicit non-goals (this build)

- No live/external place API (Google Places, OpenTripMap, etc.) — the
  knowledge base is curated at build time, not fetched at runtime.
- No user accounts, saved trips, or search history — each search is
  stateless.
- No maps, images, or geolocation — text-only cards.
- No guarantee of covering every place name on Earth — coverage is a curated
  set of popular destinations, with an honest "not found" fallback rather than
  a hallucinated list for obscure inputs.

## Constraints

- **Engine**: local — Claude (via this skill) authors the destination dataset
  directly from its own knowledge at build time. No API key, no runtime LLM
  call, so answers are static and won't reflect changes after today
  (2026-07-04) — e.g. a museum that closes next year won't be known.
- **Stack**: FastAPI + HTMX (backend-leaning: server does matching + rendering,
  minimal client JS), deployed nowhere by default (local run only).

## Risks

- **Coverage gaps**: the curated dataset can only cover a finite list of
  destinations (tens, not thousands). Long-tail or hyper-local place names
  (small towns, neighborhoods) will likely miss and hit the fallback path.
  Mitigated by an honest, helpful "not found" message rather than silence or
  guesswork.
- **Staleness**: recommendations reflect Claude's training-era knowledge, not
  live conditions (opening hours, renovations, closures). Fine for a
  discovery/shortlist tool, not fine as a booking or logistics source — the UI
  should not imply real-time accuracy.
- **Fuzzy matching false positives**: matching "Georgia" (country) vs
  "Georgia" (US state), or aliases/typos, could return the wrong destination's
  list. Mitigated with a small alias table and a disambiguation prompt when
  the input is genuinely ambiguous.
