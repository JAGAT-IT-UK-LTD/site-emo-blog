#!/usr/bin/env python3
"""Hide the articles in data/google-noindex.txt from Google only, and keep them out of sitemap.xml.

  python3 -I tools/google_index.py           add or remove the tag so it matches the list, prune the sitemap
  python3 -I tools/google_index.py --check   change nothing, exit 1 if a page or the sitemap is out of step

The tag is <meta name="googlebot" content="noindex">. Other search engines ignore it, so the
Bing, Yahoo and DuckDuckGo visitors (most of this site's traffic) are not touched.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://earningmoneyonline.co.uk"
TAG = '<meta name="googlebot" content="noindex">'
BLOCK = re.compile(r"[ \t]*<url>\s*<loc>([^<]+)</loc>.*?</url>\n?", re.S)


def path(*p):
    return os.path.join(ROOT, *p)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def main():
    check = "--check" in sys.argv
    hidden = {l.strip() for l in read(path("data", "google-noindex.txt")).splitlines() if l.strip() and not l.startswith("#")}
    bad = [s for s in sorted(hidden) if not os.path.exists(path("articles", s + ".html"))]
    changed = 0
    for f in sorted(os.listdir(path("articles"))):
        if not f.endswith(".html"):
            continue
        p = path("articles", f)
        s = read(p)
        want, has = f[:-5] in hidden, TAG in s
        if want == has:
            continue
        if check:
            bad.append(f)
        elif want:
            assert "</title>" in s, f
            write(p, s.replace("</title>", "</title>\n" + TAG, 1))
        else:
            write(p, s.replace("\n" + TAG, "", 1).replace(TAG, "", 1))
        changed += 1
    urls = {"%s/articles/%s.html" % (SITE, h) for h in hidden}
    sm = read(path("sitemap.xml"))
    listed = [u for u in BLOCK.findall(sm) if u.strip() in urls]
    if check:
        bad += listed
    elif listed:
        write(path("sitemap.xml"), BLOCK.sub(lambda m: "" if m.group(1).strip() in urls else m.group(0), sm))
    if check and bad:
        print("FAIL, out of step:", len(bad), bad[:5])
        return 1
    print("ok: %d hidden from Google, %d pages changed, %d sitemap entries removed" % (len(hidden), 0 if check else changed, 0 if check else len(listed)))
    return 0


sys.exit(main())
