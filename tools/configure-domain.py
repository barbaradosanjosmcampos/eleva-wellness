"""Set canonical and social URLs and generate the sitemap for an HTTPS origin."""
import argparse
from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("origin", help="Final HTTPS origin, without a path")
args = parser.parse_args()
origin = args.origin.rstrip("/")
url = urlsplit(origin)
if not re.fullmatch(r"https://[A-Za-z0-9.-]+(?::[0-9]+)?", origin) or not url.hostname:
    parser.error("Use a full HTTPS origin such as https://www.example.com")

public = Path(__file__).resolve().parent.parent / "public"
locations = []
for file in sorted(public.rglob("index.html")):
    relative = file.parent.relative_to(public).as_posix()
    page_url = origin + ("/" if relative == "." else f"/{relative}/")
    locations.append(page_url)
    image_url = origin + "/assets/social-card.jpg"
    html = file.read_text(encoding="utf-8")
    html = re.sub(r"<!-- public URLs -->.*?<!-- end public URLs -->\n", "", html, flags=re.S)
    metadata = "\n".join([
        "<!-- public URLs -->",
        f'<link rel="canonical" href="{escape(page_url, quote=True)}">',
        f'<meta property="og:url" content="{escape(page_url, quote=True)}">',
        f'<meta property="og:image" content="{escape(image_url, quote=True)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="ELEVA WELLNESS. Elevate Your Everyday Wellness.">',
        '<meta name="twitter:card" content="summary_large_image">',
        "<!-- end public URLs -->",
    ])
    html = html.replace('<meta name="twitter:card" content="summary">\n', "")
    file.write_text(html.replace("</head>", f"{metadata}\n</head>"), encoding="utf-8")

entries = "\n".join(f"  <url><loc>{escape(location)}</loc></url>" for location in locations)
(public / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f"{entries}\n</urlset>\n", encoding="utf-8"
)
(public / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n", encoding="utf-8"
)
