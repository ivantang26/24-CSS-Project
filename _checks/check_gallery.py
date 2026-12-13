"""Check the gallery against local files without a server or third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
FILES = {p.name for p in ROOT.iterdir() if p.is_file() and not p.name.startswith(".")}
errors = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.styles = []
        self.scripts = []
        self.entries = {}
        self.titles = []
        self.in_title = False
        self.viewport = False
        self.feed((ROOT / path).read_text(encoding="utf-8"))
        self.close()

    def error(self, message):
        errors.append(f"{self.path}: {message}")

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "title":
            self.in_title = True
            self.titles.append("")
        if tag == "meta" and attr.get("name") == "viewport":
            self.viewport = "width=device-width" in attr.get("content", "")
        if tag == "img" and "alt" not in attr:
            self.error(f"missing alt on {attr.get('src')}")
        if tag == "link" and "</head" in self.get_starttag_text():
            self.error("unterminated link tag before </head>")

        url = urlsplit(attr.get("href") or attr.get("src") or "")
        if url.scheme or url.netloc or not url.path:
            return
        name = unquote(url.path)
        # Compare exact filenames even on a case-insensitive local filesystem.
        if name not in FILES:
            self.error(f"missing or miscapitalised file {name}")
        if tag == "link" and attr.get("rel") == "stylesheet":
            self.styles.append(name)
        if tag == "script":
            self.scripts.append(name)
        if tag == "a" and "data-css" in attr:
            if name in self.entries:
                self.error(f"duplicate demo {name}")
            self.entries[name] = (attr["data-css"], attr.get("data-js"))

    def handle_data(self, data):
        if self.in_title:
            self.titles[-1] += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


pages = {name: Page(name) for name in sorted(FILES) if name.endswith(".html")}
titles = set()
for page in pages.values():
    if len(page.titles) != 1 or not page.titles[0].strip() or page.titles[0] in titles:
        page.error("expected a single, distinct page title")
    titles.update(page.titles)
    if not page.viewport:
        page.error("missing device-width viewport")
    if len(page.styles) != 1:
        page.error(f"expected one local stylesheet, got {page.styles}")

index = pages.pop("index.html")
for name, page in pages.items():
    if name not in index.entries:
        index.error(f"missing demo {name}")
        continue
    css, js = index.entries[name]
    if page.styles != [css] or page.scripts != ([js] if js else []):
        index.error(f"source links do not match {name}")
for name in index.entries.keys() - pages.keys():
    index.error(f"unexpected demo {name}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked the gallery, {len(pages)} demos and their local references.")
