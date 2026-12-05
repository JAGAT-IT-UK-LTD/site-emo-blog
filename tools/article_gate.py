#!/usr/bin/env python3
"""Quality gate for NEW articles before they are published (5 Dec 2026). Standard library only.

  python3 -I tools/article_gate.py articles/new-slug.html [more.html ...]

Exit 0 only when every file passes. The n8n article flow must run this and publish nothing that fails.
Spec and reasons: docs/N8N-ARTICLE-SPEC.md. Google's scaled content abuse policy is the risk this gate
guards against: every article needs real data, a direct answer, an FAQ and must not copy another page.
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANNED = [r"guarantee(d)? (a )?pass", r"\bpass guaranteed\b", r"\b\d[\d,]* (happy )?customers\b", r"\bthousands of (users|customers|readers)\b",
          r"\btrusted by\b", r"\b5[- ]star\b", r"\breviews? (say|rate)\b", r"\bbest in the uk\b", r"\b#1\b"]
OFFICIAL = r"gov\.uk|ons\.gov\.uk|bankofengland|ofgem|fca\.org|legislation\.gov|nhs\.uk|hmrc|dvla|dvsa|ofcom|acas|which\.co\.uk|citizensadvice|nationalcareers"


def mark(name, s):
    m = re.search(r"<!--emo:%s-->(.*?)<!--/emo:%s-->" % (name, name), s, re.S)
    return m.group(1) if m else ""


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def shingles(t, n=8):
    w = re.findall(r"[a-z0-9£%]+", t.lower())
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def check(path, corpus):
    s = open(path, encoding="utf-8").read()
    body, sf, h1 = mark("body", s), mark("sf", s), text(mark("h1", s))
    title = text(re.search(r"<title>(.*?)</title>", s, re.S).group(1)) if "<title>" in s else ""
    desc = (re.search(r'<meta name="description" content="([^"]*)"', s) or [None, ""])[1]
    bt = text(body)
    errs = []
    words = len(bt.split())
    if words < 900:
        errs.append("too thin: %d words, need 900" % words)
    first = text(sf) or text((re.search(r"<p[^>]*>(.*?)</p>", body, re.S) or [None, ""])[1])
    if not first or len(first.split()) > 90 or not re.search(r"\d|\byes\b|\bno\b", first, re.I):
        errs.append("first paragraph must answer directly in under 90 words, with a figure or a yes/no")
    if "<table" not in body:
        errs.append("needs one table of real data")
    if not re.search(r'href="https?://[^"]*(%s)' % OFFICIAL, body, re.I):
        errs.append("needs at least one link to an official or primary source")
    faq = re.search(r"<h2[^>]*>\s*Frequently asked.*?</h2>(.*?)(?=<h2|$)", body, re.S | re.I)
    qs = len(re.findall(r"\?\s*</(h3|strong)>", faq.group(1))) if faq else 0
    if qs < 3:
        errs.append("needs a Frequently asked section with 3 or more questions (found %d)" % qs)
    if not (30 <= len(title) <= 65):
        errs.append("title must be 30 to 65 characters (is %d)" % len(title))
    if not (120 <= len(desc) <= 165):
        errs.append("description must be 120 to 165 characters (is %d)" % len(desc))
    if re.search("[—–]", bt):
        errs.append("no long dashes")
    for b in BANNED:
        if re.search(b, bt, re.I):
            errs.append("claim not allowed: /%s/" % b)
    me = shingles(bt)
    for other, (oh1, osh) in corpus.items():
        if other == os.path.basename(path):
            continue
        if oh1 and oh1.lower() == h1.lower():
            errs.append("same headline as %s" % other)
        if me and osh:
            overlap = len(me & osh) / len(me)
            if overlap > 0.15:
                errs.append("copies %s (%.0f%% shared 8 word runs)" % (other, overlap * 100))
    return errs


def main(paths):
    corpus = {}
    for f in glob.glob(os.path.join(ROOT, "articles", "*.html")):
        s = open(f, encoding="utf-8", errors="replace").read()
        corpus[os.path.basename(f)] = (text(mark("h1", s)), shingles(text(mark("body", s))))
    bad = 0
    for p in paths:
        errs = check(p, corpus)
        if errs:
            bad += 1
            print("FAIL %s" % p)
            for e in errs:
                print("  - " + e)
        else:
            print("ok   %s" % p)
    print("%d of %d passed" % (len(paths) - bad, len(paths)))
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
