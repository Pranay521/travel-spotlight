"""Travel Spotlight — FastAPI + HTMX.

Type a place name, get the 5 best places to visit there. Server-rendered
(Jinja2) with HTMX for the search interaction. No database, no external API:
the destination knowledge base is a curated, in-memory dataset
(app/data/destinations.py) authored at build time.

Run locally:  uvicorn app.main:app --reload --port 8000
"""
from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.data.destinations import featured_destinations, find_destination

APP_NAME = os.environ.get("APP_NAME", "Travel Spotlight")
APP_TAGLINE = os.environ.get(
    "APP_TAGLINE", "Type a place. Get the 5 best places to visit there."
)
MAX_QUERY_LEN = 100

BASE_DIR = Path(__file__).resolve().parent.parent
app = FastAPI(title=APP_NAME)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def _toast(html: str, message: str, status_code: int = 200) -> HTMLResponse:
    """Return an HTMX fragment plus a toast message.

    The toast travels in the `X-Toast` HTTP header, which MUST be latin-1
    (ASCII) safe — a stray unicode char (arrow, checkmark, em-dash, emoji) in
    a header value raises UnicodeEncodeError and 500s the response. Always
    build toasts through this helper so that can never happen.
    """
    safe = (message or "").encode("ascii", "replace").decode("ascii")
    return HTMLResponse(html, status_code=status_code, headers={"X-Toast": safe})


# Inline SVG icons (stroke=currentColor) so the nav has no external asset deps.
_ICONS = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
    "map": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M9 3 4 5v16l5-2 6 2 5-2V3l-5 2-6-2Z"/><line x1="9" y1="3" x2="9" y2="19"/><line x1="15" y1="5" x2="15" y2="21"/></svg>',
}

NAV = [
    {"key": "search", "label": "Search", "href": "/", "icon": _ICONS["search"]},
    {"key": "roadmap", "label": "Roadmap", "href": "/roadmap", "icon": _ICONS["map"]},
]

# Category -> badge color modifier (fixed 7-category set from the PRD).
CATEGORY_BADGE = {
    "Landmark": "badge--accent",
    "Museum": "badge--purple",
    "Nature": "badge--success",
    "Neighborhood": "badge--teal",
    "Food & Culture": "badge--warning",
    "Religious Site": "badge--danger",
    "Viewpoint": "",
}

# Roadmap surface — every generated app advertises what's built vs. coming.
ROADMAP = [
    {"title": "45-destination search with rich cards", "state": "done", "note": "Shipped in v0.1"},
    {"title": "Copy-as-text & print-friendly results", "state": "done", "note": "Shipped in v0.1"},
    {"title": "Expand dataset coverage", "state": "planned", "note": "See POST_LAUNCH_PHASE1.md"},
    {"title": "Fuzzy/typo-tolerant matching", "state": "planned", "note": "See POST_LAUNCH_PHASE1.md"},
]


def ctx(request: Request, active: str, **extra):
    return {
        "request": request,
        "app_name": APP_NAME,
        "app_tagline": APP_TAGLINE,
        "nav": NAV,
        "active": active,
        **extra,
    }


@app.get("/", response_class=HTMLResponse)
def search_page(request: Request):
    return templates.TemplateResponse(
        request,
        "pages/search.html",
        ctx(request, "search", featured=featured_destinations()[:4]),
    )


@app.post("/search", response_class=HTMLResponse)
def search(request: Request, place: str = Form("")):
    query = (place or "").strip()

    if not query:
        return templates.get_template("partials/search_prompt.html").render(
            ctx(request, "search", message="Type a place name to get started.")
        )

    if len(query) > MAX_QUERY_LEN:
        return templates.get_template("partials/search_prompt.html").render(
            ctx(
                request,
                "search",
                message=f"That's a bit long — try a shorter place name (under {MAX_QUERY_LEN} characters).",
            )
        )

    destination = find_destination(query)

    if destination is None:
        html = templates.get_template("partials/not_found.html").render(
            ctx(
                request,
                "search",
                query=query,
                featured=featured_destinations(),
            )
        )
        return HTMLResponse(html)

    html = templates.get_template("partials/results.html").render(
        ctx(
            request,
            "search",
            destination=destination,
            category_badge=CATEGORY_BADGE,
        )
    )
    return HTMLResponse(html)


@app.get("/roadmap", response_class=HTMLResponse)
def roadmap_page(request: Request):
    return templates.TemplateResponse(
        request, "pages/roadmap.html", ctx(request, "roadmap", roadmap=ROADMAP)
    )


@app.get("/healthz", response_class=PlainTextResponse)
def healthz():
    return "ok"
