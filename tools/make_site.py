#!/usr/bin/env python3
"""Build the website's shared header and footer, and its document pages.

The guide, privacy policy, license and third-party notices are read on the site itself,
with the same look, instead of sending visitors to GitHub. This script writes
docs/guide.html, privacy.html, license.html and notices.html from docs/GUIDE.md,
PRIVACY.md, LICENSE and NOTICE, and puts the same header and footer on the home page
(between its <!-- site:header --> and <!-- site:footer --> markers).

Usage: python3 tools/make_site.py     (after changing any of those documents)
"""

from __future__ import annotations

import html
import re
from collections.abc import Callable
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"
GITHUB = "https://github.com/UbuntuTools/macify"

GITHUB_MARK = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 '
    "2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94"
    "-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07"
    "-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 "
    "4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29"
    '.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/>'
    "</svg>"
)

NAV = [("features", "Features"), ("look", "Screenshots"), ("safety", "Safety"), ("install", "Install"),
       ("releases", "What's new"), ("faq", "Questions")]  # fmt: skip


def header(home: str) -> str:
    """The site header; `home` is "" on the home page and "index.html" elsewhere."""
    links = "\n".join(f'        <li><a href="{home}#{anchor}">{label}</a></li>' for anchor, label in NAV)
    return f"""<header class="site-header" id="top">
    <nav class="nav wrap" aria-label="Main">
      <a class="brand" href="{home or "#top"}"><img src="assets/img/icon.svg" alt="">Macify</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav-links">
        <span class="sr-only">Menu</span>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
      <ul class="nav-links" id="nav-links">
{links}
      </ul>
      <a class="btn btn-ghost" href="{GITHUB}">{GITHUB_MARK}GitHub</a>
    </nav>
  </header>"""  # noqa: E501


def footer(home: str) -> str:
    """The site footer; `home` is "" on the home page and "index.html" elsewhere."""
    return f"""<footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          <a class="brand" href="{home or "#top"}"><img src="assets/img/icon.svg" alt="">Macify</a>
          <p>A calm, Mac-inspired desktop for Ubuntu, from the boot screen to the dock. Free software, fully reversible.
            Part of Ubuntu Tools.</p>
          <a class="btn btn-ghost" href="{GITHUB}">{GITHUB_MARK}Source on GitHub</a>
        </div>
        <div class="footer-col">
          <h4>Product</h4>
          <ul>
            <li><a href="{home}#features">Features</a></li>
            <li><a href="{home}#install">Install</a></li>
            <li><a href="{home}#releases">What's new</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Help</h4>
          <ul>
            <li><a href="guide.html">Guide</a></li>
            <li><a href="{home}#faq">Questions</a></li>
            <li><a href="{GITHUB}/issues/new/choose">Report a problem</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h4>Legal</h4>
          <ul>
            <li><a href="privacy.html">Privacy &amp; cookies</a></li>
            <li><a href="license.html">License (GPL v3)</a></li>
            <li><a href="notices.html">Third-party notices</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Jose David Carranza Angarita · <a href="https://ubuntutools.github.io/dictado/">Dictado</a> ·
          <a href="https://github.com/UbuntuTools">Ubuntu Tools</a></span>
        <span>No cookies · No tracking · No account</span>
      </div>
      <p class="note">Built on WhiteSur and GNOME extensions, each under its own license. macOS is a trademark of
        Apple Inc. Macify is an independent project, not affiliated with Apple or Canonical.</p>
    </div>
  </footer>"""


# ----- Markdown (only what the project's documents use) -----


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r'(?<![">])(https?://[^\s<)]+[^\s<).,;])', r'<a href="\1">\1</a>', text)


def markdown(source: str) -> str:
    out: list[str] = []
    paragraph: list[str] = []
    items: list[str] = []
    lines = source.splitlines()

    def flush() -> None:
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>")
            items.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            flush()
            block = []
            index += 1
            while index < len(lines) and not lines[index].startswith("```"):
                block.append(lines[index])
                index += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(block), quote=False)}</code></pre>")
        elif line.startswith("|"):
            flush()
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                rows.append([cell.strip() for cell in lines[index].strip().strip("|").split("|")])
                index += 1
            head, body = rows[0], rows[2:]
            out.append(
                "<table><thead><tr>"
                + "".join(f"<th>{inline(c)}</th>" for c in head)
                + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in body)
                + "</tbody></table>"
            )
            continue
        elif match := re.match(r"(#{1,3}) (.+)", line):
            flush()
            level = len(match.group(1))
            out.append(f"<h{level}>{inline(match.group(2))}</h{level}>")
        elif line.startswith("- "):
            if paragraph:
                flush()
            items.append(line[2:])
        elif line.startswith("  ") and items:
            items[-1] += " " + line.strip()
        elif not line.strip():
            flush()
        else:
            if items:
                flush()
            paragraph.append(line.strip())
        index += 1
    flush()
    return "\n".join(out)


def plain(source: str) -> str:
    """Legal text as it is, with its own line breaks."""
    return f'<pre class="plain">{html.escape(source, quote=False)}</pre>'


def notices(source: str) -> str:
    title, _, rest = source.partition("\n")
    return markdown(f"# {title.split('—')[-1].strip().capitalize()}\n{rest}")


# ----- pages -----

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'none'">
  <title>{title} — Macify</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#120f1d">
  <link rel="icon" href="assets/img/icon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/site.css">
  <script src="assets/js/site.js" defer></script>
</head>
<body>
  <div class="ambient" aria-hidden="true"><span></span><span></span><span></span></div>
  {header}
  <main class="wrap doc">
{body}
  </main>
  {footer}
</body>
</html>
"""  # noqa: E501

PAGES: list[tuple[str, str, str, Callable[[], str]]] = [
    (
        "guide",
        "Guide",
        "What Macify changes, how to install, check, restore and uninstall it.",
        lambda: markdown((DOCS / "GUIDE.md").read_text(encoding="utf-8").replace("# Macify\n", "# Guide\n", 1)),
    ),
    (
        "privacy",
        "Privacy & cookies",
        "Macify collects nothing; its website uses no cookies.",
        lambda: markdown((REPO / "PRIVACY.md").read_text(encoding="utf-8").replace(" — Macify\n", "\n", 1)),
    ),
    (
        "license",
        "License",
        "Macify is free software under the GNU General Public License, version 3.",
        lambda: (
            "<h1>License</h1>\n<p>Macify is free software under the GNU General Public License, version 3. "
            "You may use, study, share and change it under these terms.</p>\n"
            + plain((REPO / "LICENSE").read_text(encoding="utf-8"))
        ),
    ),
    (
        "notices",
        "Third-party notices",
        "Fonts, themes and extensions Macify uses, each under its own license.",
        lambda: notices((REPO / "NOTICE").read_text(encoding="utf-8")),
    ),
]


def _replace_between(text: str, name: str, content: str) -> str:
    start, end = f"<!-- site:{name} -->", f"<!-- /site:{name} -->"
    i, j = text.index(start) + len(start), text.index(end)
    return text[:i] + "\n  " + content + "\n  " + text[j:]


def build() -> list[Path]:
    written = []
    for name, title, description, body in PAGES:
        page = PAGE.format(
            title=html.escape(title),
            description=html.escape(description),
            body=body(),
            header=header("index.html"),
            footer=footer("index.html"),
        )
        target = DOCS / f"{name}.html"
        target.write_text(page, encoding="utf-8")
        written.append(target)
    index = DOCS / "index.html"
    text = index.read_text(encoding="utf-8")
    text = _replace_between(text, "header", header(""))
    text = _replace_between(text, "footer", footer(""))
    index.write_text(text, encoding="utf-8")
    return [*written, index]


if __name__ == "__main__":
    for path in build():
        print(path.relative_to(REPO))
