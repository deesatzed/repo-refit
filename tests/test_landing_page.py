from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
INDEX = SITE / "index.html"
STYLES = SITE / "styles.css"
SCRIPT = SITE / "script.js"
WORKFLOW = ROOT / ".github" / "workflows" / "pages.yml"


class LandingPageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[str] = []
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.scripts: list[str] = []
        self.stylesheets: list[str] = []
        self.images: list[str] = []
        self.h1_count = 0
        self.text: list[str] = []
        self.attributes: list[tuple[str, dict[str, str]]] = []

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        values = {key: value or "" for key, value in attrs}
        self.tags.append(tag)
        self.attributes.append((tag, values))
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "a" and values.get("href"):
            self.links.append(values["href"])
        if tag == "script" and values.get("src"):
            self.scripts.append(values["src"])
        if tag == "link" and "stylesheet" in values.get("rel", "").split():
            self.stylesheets.append(values.get("href", ""))
        if tag == "img" and values.get("src"):
            self.images.append(values["src"])

    def handle_data(self, data: str) -> None:
        value = " ".join(data.split())
        if value:
            self.text.append(value)


@pytest.fixture
def page() -> tuple[LandingPageParser, str]:
    html = INDEX.read_text(encoding="utf-8") if INDEX.is_file() else ""
    parser = LandingPageParser()
    parser.feed(html)
    return parser, html


def test_landing_page_publication_files_exist() -> None:
    required = [INDEX, STYLES, SCRIPT, SITE / ".nojekyll", WORKFLOW]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    assert not missing, f"missing landing-page files: {missing}"


def test_landing_page_has_semantic_structure(
    page: tuple[LandingPageParser, str],
) -> None:
    parser, _ = page
    assert parser.h1_count == 1
    assert {"header", "nav", "main", "footer"}.issubset(parser.tags)
    assert {
        "main",
        "problem",
        "method",
        "experiment",
        "status",
        "roadmap",
        "principles",
    }.issubset(parser.ids)


def test_landing_page_keeps_verified_active_and_gated_claims_separate(
    page: tuple[LandingPageParser, str],
) -> None:
    parser, _ = page
    visible_text = " ".join(parser.text)
    for phrase in (
        "Section 0",
        "Active research",
        "Verified substrate",
        "Gated",
        "not yet run",
        "not implemented",
    ):
        assert phrase in visible_text


def test_landing_page_links_to_governing_repository_truth(
    page: tuple[LandingPageParser, str],
) -> None:
    parser, _ = page
    assert "https://github.com/deesatzed/repo-refit" in parser.links
    assert (
        "https://github.com/deesatzed/repo-refit/blob/main/GOAL.md" in parser.links
    )
    assert (
        "https://github.com/deesatzed/repo-refit/blob/main/ROADMAP.md"
        in parser.links
    )


def test_landing_page_uses_only_local_runtime_assets(
    page: tuple[LandingPageParser, str],
) -> None:
    parser, html = page
    assert parser.stylesheets == ["styles.css"]
    assert parser.scripts == ["script.js"]
    for reference in parser.stylesheets + parser.scripts + parser.images:
        assert not reference.startswith(("http://", "https://", "//"))
        assert (SITE / reference).is_file(), f"missing local asset: {reference}"
    css = STYLES.read_text(encoding="utf-8") if STYLES.is_file() else ""
    assert "@import" not in css
    assert "url(http" not in css.lower()
    assert "<form" not in html.lower()
    assert "<iframe" not in html.lower()
    for marker in ("google-analytics", "gtag(", "segment.com", "plausible", "umami"):
        assert marker not in html.lower()


def test_landing_page_exposes_accessible_navigation(
    page: tuple[LandingPageParser, str],
) -> None:
    parser, _ = page
    links = [attrs for tag, attrs in parser.attributes if tag == "a"]
    buttons = [attrs for tag, attrs in parser.attributes if tag == "button"]
    assert any(attrs.get("class") == "skip-link" and attrs.get("href") == "#main" for attrs in links)
    assert any(
        attrs.get("aria-controls") == "primary-nav"
        and attrs.get("aria-expanded") == "false"
        and attrs.get("aria-label")
        for attrs in buttons
    )


def test_landing_page_css_has_responsive_accessible_contract() -> None:
    assert STYLES.is_file(), "site/styles.css must exist"
    css = STYLES.read_text(encoding="utf-8")
    assert css.count("{") == css.count("}")
    for contract in (
        ":focus-visible",
        "@media (max-width:",
        "prefers-reduced-motion",
        "--color-ink",
        "--color-signal",
    ):
        assert contract in css


def test_landing_page_script_progressively_enhances_navigation() -> None:
    assert SCRIPT.is_file(), "site/script.js must exist"
    script = SCRIPT.read_text(encoding="utf-8")
    for contract in (
        "aria-expanded",
        "data-open",
        "Escape",
        "IntersectionObserver",
        "prefers-reduced-motion",
    ):
        assert contract in script


def test_pages_workflow_deploys_only_static_site() -> None:
    assert WORKFLOW.is_file(), ".github/workflows/pages.yml must exist"
    workflow = WORKFLOW.read_text(encoding="utf-8")
    for contract in (
        "actions/checkout@v4",
        "actions/configure-pages@v5",
        "actions/upload-pages-artifact@v3",
        "actions/deploy-pages@v4",
        "path: site",
        "pages: write",
        "id-token: write",
    ):
        assert contract in workflow
