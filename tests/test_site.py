"""The website: generated pages are current, links stay on the site, downloads are verified."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def load_make_site():  # type: ignore[no-untyped-def]
    spec = importlib.util.spec_from_file_location("make_site", ROOT / "tools" / "make_site.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_site_pages_match_their_documents() -> None:
    make_site = load_make_site()
    before = {path: path.read_text(encoding="utf-8") for path in DOCS.glob("*.html")}
    try:
        for path in make_site.build():
            assert path.read_text(encoding="utf-8") == before.get(path), f"run tools/make_site.py: {path.name}"
    finally:
        for path, text in before.items():
            path.write_text(text, encoding="utf-8")


def test_footer_keeps_visitors_on_the_site() -> None:
    page = (DOCS / "index.html").read_text(encoding="utf-8")
    footer = page[page.index('<footer class="site-footer">') :]
    for name in ("guide.html", "privacy.html", "license.html", "notices.html"):
        assert f'href="{name}"' in footer
        assert (DOCS / name).is_file()
    assert "/blob/main/" not in footer


def test_every_page_has_a_strict_content_security_policy() -> None:
    for page in DOCS.glob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert "Content-Security-Policy" in text, page.name
        assert "object-src 'none'" in text, page.name
        assert "unsafe-inline" not in text, page.name


def test_installer_refuses_unverified_packages() -> None:
    script = (DOCS / "install.sh").read_text(encoding="utf-8")
    assert "published no fingerprint" in script
    assert "--proto-redir '=https'" in script
    assert 'REPO="UbuntuTools/macify"' in script


def test_local_links_and_images_exist() -> None:
    import re

    page = (DOCS / "index.html").read_text(encoding="utf-8")
    for target in re.findall(r'(?:src|href|poster)="([^"#:]+)"', page):
        assert (DOCS / target).exists(), target
