
import argparse
import json
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from html.parser import HTMLParser


class SEOParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.canonical = ""
        self.language = ""
        self.headings = []
        self.images = []
        self.capture = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)

        if tag == "html":
            self.language = attrs.get("lang", "")

        elif tag == "title":
            self.capture = "title"

        elif tag == "meta":
            if attrs.get("name", "").lower() == "description":
                self.description = attrs.get("content", "")

        elif tag == "link":
            if "canonical" in attrs.get("rel", "").lower().split():
                self.canonical = attrs.get("href", "")

        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append({"tag": tag, "text": ""})
            self.capture = tag

        elif tag == "img":
            self.images.append({
                "src": attrs.get("src", ""),
                "alt": attrs.get("alt", ""),
                "has_alt": "alt" in attrs
            })

    def handle_data(self, data):
        if self.capture == "title":
            self.title += data
        elif self.capture and self.headings:
            self.headings[-1]["text"] += data

    def handle_endtag(self, tag):
        if tag == self.capture:
            self.capture = None


def audit_page(url):
    if urlparse(url).scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    request = Request(
        url,
        headers={"User-Agent": "ArabicWordPressSEOToolkit/0.1"}
    )

    with urlopen(request, timeout=20) as response:
        encoding = response.headers.get_content_charset() or "utf-8"
        html = response.read(5000000).decode(encoding, errors="replace")
        status = response.status
        final_url = response.geturl()

    parser = SEOParser()
    parser.feed(html)

    title = parser.title.strip()
    description = parser.description.strip()
    h1 = [h for h in parser.headings if h["tag"] == "h1"]
    missing_alt = [i for i in parser.images if not i["has_alt"]]
    empty_alt = [i for i in parser.images if i["has_alt"] and not i["alt"].strip()]
    long_alt = [i for i in parser.images if len(i["alt"]) > 100]

    issues = []

    if not title:
        issues.append("Missing title")
    elif len(title) > 60:
        issues.append("Title exceeds 60 characters")

    if not description:
        issues.append("Missing meta description")
    elif len(description) > 155:
        issues.append("Meta description exceeds 155 characters")

    if len(h1) != 1:
        issues.append("Review H1 heading count")

    if not parser.canonical:
        issues.append("Missing canonical URL")

    if not parser.language:
        issues.append("Missing HTML language attribute")

    if missing_alt:
        issues.append("Images without ALT attributes")

    if long_alt:
        issues.append("Images with ALT text exceeding 100 characters")

    return {
        "url": url,
        "final_url": final_url,
        "status": status,
        "language": parser.language,
        "title": title,
        "title_length": len(title),
        "meta_description": description,
        "description_length": len(description),
        "canonical": parser.canonical,
        "h1_count": len(h1),
        "headings": parser.headings,
        "total_images": len(parser.images),
        "missing_alt": missing_alt,
        "empty_alt": empty_alt,
        "long_alt": long_alt,
        "issues": issues
    }


if __name__ == "__main__":
    cli = argparse.ArgumentParser(
        description="Arabic WordPress SEO Audit Tool"
    )
    cli.add_argument("url", help="Website page URL")
    args = cli.parse_args()

    try:
        report = audit_page(args.url)
        print(json.dumps(report, ensure_ascii=False, indent=2))
    except Exception as error:
        raise SystemExit(f"Audit failed: {error}")
