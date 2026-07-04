"""Behavioral tests for the /search endpoint, mapped to PRD P0 acceptance criteria."""


def test_search_page_loads(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "Where are you headed" in resp.text


def test_known_destination_returns_five_place_cards(client):
    resp = client.post("/search", data={"place": "Kyoto"})
    assert resp.status_code == 200
    assert "Showing results for Kyoto, Japan" in resp.text
    # Every seeded Kyoto place name should appear in the rendered fragment.
    for name in ["Fushimi Inari Taisha", "Kyoto National Museum", "Gion", "Kinkaku-ji", "Arashiyama Bamboo Grove"]:
        assert name in resp.text
    assert resp.text.count('class="card place-card"') == 5


def test_result_cards_include_category_and_why_visit(client):
    resp = client.post("/search", data={"place": "Paris"})
    assert "Landmark" in resp.text
    assert "Why visit:" in resp.text


def test_alias_resolves_to_canonical_destination(client):
    resp = client.post("/search", data={"place": "NYC"})
    assert "New York City" in resp.text
    resp2 = client.post("/search", data={"place": "the big apple"})
    assert "New York City" in resp2.text


def test_case_insensitive_and_whitespace_tolerant(client):
    resp = client.post("/search", data={"place": "  kyoto  "})
    assert "Kyoto, Japan" in resp.text


def test_unknown_place_shows_honest_not_found_panel(client):
    resp = client.post("/search", data={"place": "Smallville"})
    assert resp.status_code == 200
    assert "don&#39;t have" in resp.text or "don't have" in resp.text
    # Featured destinations should be offered as a next step.
    assert "Paris, France" in resp.text


def test_empty_query_shows_friendly_prompt_not_error(client):
    resp = client.post("/search", data={"place": ""})
    assert resp.status_code == 200
    assert "Type a place name to get started" in resp.text


def test_overlong_query_rejected_gracefully(client):
    resp = client.post("/search", data={"place": "x" * 200})
    assert resp.status_code == 200
    assert "shorter place name" in resp.text


def test_healthz(client):
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.text == "ok"


def test_roadmap_page_loads(client):
    resp = client.get("/roadmap")
    assert resp.status_code == 200
    assert "Roadmap" in resp.text
