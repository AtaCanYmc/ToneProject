"""Build the Tone website into _site/.

docs/*.md is the only source for the published guides. This script renders each
guide, adds the landing page and shared files, and fails if a local link or
anchor in the output is broken.
"""
import html
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "_site"
BASE_URL = "https://atacanymc.com.tr/ToneProject/"
REPO_URL = "https://github.com/AtaCanYmc/ToneProject"

# Source file, output file, navigation label. Order sets the sidebar order.
GUIDES = [
    ("index.md", "docs.html", "Overview"),
    ("user-manual.md", "user-manual.html", "User manual"),
    ("interaction-and-modes.md", "interaction-and-modes.html", "Interaction and modes"),
    ("hardware-architecture.md", "hardware-architecture.html", "Hardware"),
    ("bluetooth-protocol.md", "bluetooth-protocol.html", "Bluetooth protocol"),
    ("design-philosophy.md", "design-philosophy.html", "Design"),
]
OUTPUT_FOR = {source: output for source, output, _ in GUIDES}


def fill(template, values):
    """Replace every {{name}} in one pass, so inserted content is never re-read."""
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template)


def site_link(target):
    """Turn a link written for docs/ on GitHub into a link on the website."""
    if re.match(r"[a-z]+:|#", target):
        return target
    path, _, anchor = target.partition("#")
    anchor = f"#{anchor}" if anchor else ""
    if path in OUTPUT_FOR:
        return OUTPUT_FOR[path] + anchor
    if path.startswith("../assets/"):
        return path.removeprefix("../")
    if path.startswith("../") and (ROOT / "docs" / path).exists():
        return f"{REPO_URL}/blob/main/{path.removeprefix('../')}{anchor}"
    raise SystemExit(f"docs/: cannot resolve link {target!r}")


def render_callouts(text):
    """Convert GitHub callouts (> [!NOTE]) to HTML, which Python-Markdown lacks."""
    def callout(match):
        kind = match.group(1).lower()
        body = re.sub(r"^> ?", "", match.group(2), flags=re.M)
        return (f'<aside class="callout {kind}"><strong>{kind.capitalize()}</strong>\n'
                f"{markdown.markdown(body)}\n</aside>\n")
    return re.sub(r"^> \[!(\w+)\]\n((?:>.*\n?)+)", callout, text, flags=re.M)


def render_guide(source):
    text = (ROOT / "docs" / source).read_text(encoding="utf-8")
    title = re.match(r"# (.+)", text).group(1)
    summary = re.search(r"^(?![#>|!\-`])\S.+$", text, re.M).group(0)
    body = markdown.markdown(
        render_callouts(text),
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        output_format="html",
    )
    body = re.sub(r'(href|src)="([^"]+)"',
                  lambda m: f'{m.group(1)}="{site_link(m.group(2))}"', body)
    body = body.replace("<table>", '<div class="table-scroll" tabindex="0" role="region" aria-label="Table"><table>')
    body = body.replace("</table>", "</table></div>")
    body = body.replace("<pre>", '<pre tabindex="0">')
    body = body.replace('<h3 id="turkce">', '<h3 id="turkce" lang="tr">')
    return title, re.sub(r"[\[\]`*]|\(http[^)]*\)", "", summary), body


class PageReader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        self.links += [attrs[name] for name in ("href", "src") if attrs.get(name)]


def check_links():
    pages = {}
    for path in OUT.glob("*.html"):
        pages[path.name] = PageReader()
        pages[path.name].feed(path.read_text(encoding="utf-8"))
    broken = []
    for name, page in pages.items():
        for link in page.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            target = unquote(parts.path) or name
            if not (OUT / target).exists():
                broken.append(f"{name}: {link}")
            elif parts.fragment and target in pages and parts.fragment not in pages[target].ids:
                broken.append(f"{name}: {link} (no such anchor)")
    return broken


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copytree(SITE / "img", OUT / "img")
    for name in ("style.css", "app.js"):
        shutil.copy(SITE / name, OUT)
    for name in ("robots.txt", "humans.txt", "llms.txt"):
        shutil.copy(ROOT / name, OUT)
    # Keep the older singular address working.
    shutil.copy(ROOT / "llms.txt", OUT / "llm.txt")

    shared = {
        "base_url": BASE_URL,
        "repo_url": REPO_URL,
        "header": (SITE / "header.html").read_text(encoding="utf-8"),
        "footer": (SITE / "footer.html").read_text(encoding="utf-8"),
    }
    landing = (SITE / "index.html").read_text(encoding="utf-8")
    (OUT / "index.html").write_text(fill(landing, shared), encoding="utf-8")

    template = (SITE / "guide.html").read_text(encoding="utf-8")
    for source, output, _ in GUIDES:
        title, summary, body = render_guide(source)
        nav = "\n".join(
            f'<li><a href="{out}"{" aria-current=page" if out == output else ""}>{label}</a></li>'
            for _, out, label in GUIDES)
        page = fill(template, shared | {
            "title": html.escape(title), "summary": html.escape(summary),
            "output": output, "source": source, "nav": nav, "body": body,
        })
        (OUT / output).write_text(page, encoding="utf-8")

    urls = "".join(f"<url><loc>{BASE_URL}{page}</loc></url>"
                   for page in ["", *OUTPUT_FOR.values()])
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")

    if broken := check_links():
        sys.exit("Broken links:\n  " + "\n  ".join(broken))
    print(f"Built {len(GUIDES) + 1} pages in {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
