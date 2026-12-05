#!/usr/bin/env python3
"""New articles written by R's n8n (Claude credit, daily cap) and published only through the gate. Standard library only.

Run by .github/workflows/emo-n8n-articles.yml. Env:
  N8N_ARTICLE_URL   n8n writer webhook (POST JSON, one article per call)
  N8N_KEY           shared key, sent as header x-jagat-key
  N8N_TOPICS_URL    optional n8n daily topic ideas (GET); new slugs are appended to the queue first
  COUNT             articles to try in this run (default 40, max 80)
  RUN_MAX_USD       stop when this run's Claude cost passes this (default 10)
  DRY               "1" = call n8n and run the gate, but publish nothing

Flow (agreed with the n8n-staff session, 5 Dec 2026):
  1. Take the lowest order items with status "todo" from data/n8n-article-queue.json, one call at a time.
  2. n8n returns title, description, h1 and body_html, every figure linked to a source checked that day.
  3. Fill a copy of a template article (only the emo: markers change; build-preview rebuilds the rest,
     including the ownership line and FAQ data).
  4. Run tools/article_gate.py on it. Pass: status "published <date>". Fail: the page is dropped (never committed,
     since nginx serves every repo file) and the item gets status "review" with the gate's reasons. Nothing that fails is published.
Spec: docs/N8N-ARTICLE-SPEC.md.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "data", "n8n-article-queue.json")
LOG = os.path.join(ROOT, "docs", "N8N-ARTICLES-LOG.md")
TEMPLATE = os.path.join(ROOT, "articles", "free-sponsor-jobs-uk-how-to-find-visa-sponsorship.html")
REVIEW = os.path.join(os.environ.get("RUNNER_TEMP") or __import__("tempfile").mkdtemp(), "n8n-articles")  # outside the repo: nginx serves repo files; uploaded as an artifact on dry runs
SITE = "https://earningmoneyonline.co.uk"
TODAY = date.today()
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
IMAGES = {  # cover photos already used on the site, one per section
    "sponsor-jobs": "4344860", "exams": "4144923", "care-homes": "29372730", "vehicle-checks": "2882234",
    "property-checks": "257344", "apis": "1181271", "save-money": "2244746",
}


def mark(name, s):
    m = re.search(r"<!--emo:%s-->(.*?)<!--/emo:%s-->" % (name, name), s, re.S)
    return m.group(1) if m else None


def put(name, s, content):
    return re.sub(r"(<!--emo:%s-->)(.*?)(<!--/emo:%s-->)" % (name, name), lambda m: m.group(1) + content + m.group(3), s, count=1, flags=re.S)


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def related(item, limit=30):
    """Existing articles to offer for internal links: same category first, then most shared words with the phrase."""
    words = set(re.findall(r"[a-z]{4,}", item.get("phrase", "").lower()))
    out = []
    for f in os.listdir(os.path.join(ROOT, "articles")):
        if not f.endswith(".html") or f == item["slug"]:
            continue
        s = open(os.path.join(ROOT, "articles", f), encoding="utf-8", errors="replace").read()
        h1, tag = text(mark("h1", s) or ""), text(mark("tag", s) or "")
        if not h1:
            continue
        score = 2 * len(words & set(re.findall(r"[a-z]{4,}", (f + " " + h1).lower()))) + (1 if tag == text(item.get("category", "")) else 0)
        out.append((score, f, h1))
    out.sort(key=lambda x: -x[0])
    return [{"slug": f, "h1": h1} for _, f, h1 in out[:limit]]


def own_live(item):
    m = re.search(r"([a-z0-9.-]+\.(?:co\.uk|com|uk))", item.get("own_site", ""))
    if not m:
        return False
    try:
        return urllib.request.urlopen(urllib.request.Request("https://" + m.group(1) + "/", headers={"user-agent": "emo-n8n-articles"}), timeout=20).status == 200
    except Exception:
        return False


def call(url, key, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"content-type": "application/json", "x-jagat-key": key})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=900).read())
    except Exception as e:  # network, 4xx, 5xx
        body = getattr(e, "read", lambda: b"")()
        try:
            return json.loads(body)
        except Exception:
            return {"ok": False, "error": "request failed: %s" % e}


def fill(item, r):
    s = open(TEMPLATE, encoding="utf-8").read()
    url = SITE + "/articles/" + item["slug"]
    t, d = html.escape(r["title"], quote=True), html.escape(r["description"], quote=True)
    img = "https://images.pexels.com/photos/%s/pexels-photo-%s.jpeg?auto=compress&amp;cs=tinysrgb&amp;w=1200" % ((IMAGES.get(item.get("section"), "2244746"),) * 2)
    meta = mark("meta", s)
    meta = re.sub(r"<title>.*?</title>", lambda _: "<title>%s</title>" % html.escape(r["title"], quote=False), meta, count=1, flags=re.S)
    for attr, k, v in (("name", "description", d), ("property", "og:title", t), ("property", "og:description", d), ("property", "og:url", url),
                       ("property", "og:image", img), ("name", "twitter:title", t), ("name", "twitter:description", d), ("name", "twitter:image", img)):
        meta = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(k)), lambda m: m.group(1) + v + m.group(2), meta, count=1)
    meta = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), meta, count=1)
    mins = max(3, round(len(text(r["body_html"]).split()) / 220))
    when = "Published %d %s %d · %d min read · Figures checked %s %d" % (TODAY.day, MONTHS[TODAY.month - 1], TODAY.year, mins, MONTHS[TODAY.month - 1], TODAY.year)
    s = put("meta", s, meta)
    s = put("tag", s, item.get("category", "Save Money"))
    s = put("h1", s, html.escape(text(r["h1"]), quote=False))
    s = put("when", s, when)
    s = put("body", s, "\n" + r["body_html"].strip() + "\n")
    return s


OWN = [  # keyword in slug or phrase -> our product domain (first match wins)
    ("mileage", "mileagecheck.projectlists.co.uk"), ("service-history", "servicehistory.projectlists.co.uk"),
    ("ev-battery", "evbattery.projectlists.co.uk"), ("import", "importcheck.projectlists.co.uk"),
    ("ex-taxi", "extaxi.projectlists.co.uk"), ("salvage", "salvagebid.projectlists.co.uk"),
    ("depreciation", "futurevalue.projectlists.co.uk"), ("parking", "pcnappeal.projectlists.co.uk"),
    ("motorhome", "caravanhistorycheck.co.uk"), ("caravan", "caravanhistorycheck.co.uk"), ("boat", "boatregister.co.uk"),
    ("plant", "plantmachinerycheck.co.uk"), ("flood", "floodriskpostcodecheck.co.uk"), ("radon", "radoncheck.co.uk"),
    ("epc", "epcrentcheck.co.uk"), ("landlord", "landlordlicencecheck.co.uk"), ("short-term-let", "shorttermletcheck.co.uk"),
    ("listed", "listedcheck.projectlists.co.uk"), ("tree", "treecheck.projectlists.co.uk"), ("cil", "cilcheck.projectlists.co.uk"),
    ("dbs", "dbscheck.projectlists.co.uk"), ("sanction", "directorcheck.projectlists.co.uk"), ("director", "directorcheck.projectlists.co.uk"),
    ("sia", "siamocktests.co.uk"), ("door-supervisor", "siamocktests.co.uk"), ("cpc", "cpcmocktest.co.uk"),
    ("seru", "serumocktestonline.co.uk"), ("life-in-the-uk", "lifeintheukmocktests.co.uk"),
    ("care", "carestaffsync.co.uk"), ("carer", "carestaffsync.co.uk"), ("sponsor", "sponsorjobuk.com"), ("visa", "sponsorjobuk.com"),
    ("skilled-worker", "sponsorjobuk.com"), ("mot", "motcheck.projectlists.co.uk"), ("car", "motcheck.projectlists.co.uk"),
]
SECTION_DEFAULT = {"sponsor-jobs": "sponsorjobuk.com", "care-homes": "carestaffsync.co.uk", "vehicle-checks": "motcheck.projectlists.co.uk"}


def map_own(idea):
    """n8n ideas sometimes say "our vehicle check sites" or "coming soon"; turn that into one real domain or ""."""
    raw = idea.get("own_site", "") or ""
    m = re.search(r"([a-z0-9.-]+\.(?:co\.uk|com|uk))", raw)
    if m:
        return m.group(1)
    if idea.get("section") == "apis" or "coming soon" in raw.lower():
        return "Jagat Data API, coming soon (no link until the hub URL is live)"
    key = (idea.get("slug", "") + " " + idea.get("phrase", "").replace(" ", "-")).lower()
    for word, dom in OWN:
        if word in key:
            return dom
    return SECTION_DEFAULT.get(idea.get("section"), "")


def merge_topics(data, url, key):
    """Append n8n's daily topic ideas to the queue: new slugs only, own site mapped to a real domain."""
    if not url:
        return 0
    try:
        r = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"x-jagat-key": key}), timeout=120).read())
    except Exception as e:
        print("topics: %s" % e)
        return 0
    have = {q["slug"] for q in data["items"]} | set(os.listdir(os.path.join(ROOT, "articles")))
    order = max([q.get("order", 0) for q in data["items"]] or [0])
    added = 0
    for idea in r.get("ideas") or []:
        slug = re.sub(r"[^a-z0-9-]", "", (idea.get("slug") or "").replace(".html", "").lower())
        if not slug or slug + ".html" in have:
            continue
        order += 1
        data["items"].append({"order": order, "section": idea.get("section", ""), "slug": slug + ".html",
                              "phrase": idea.get("phrase", ""), "category": idea.get("category", "Save Money"),
                              "own_site": map_own(idea), "status": "todo", "source": "n8n topics %s" % TODAY.isoformat()})
        have.add(slug + ".html")
        added += 1
    print("topics: %d new ideas added to the queue" % added)
    return added


def gate(path):
    p = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", "article_gate.py"), path], capture_output=True, text=True)
    return p.returncode == 0, [l.strip("- ").strip() for l in p.stdout.splitlines() if l.startswith("  - ")]


def main():
    url, key = os.environ.get("N8N_ARTICLE_URL", ""), os.environ.get("N8N_KEY", "").strip()
    if not url or not key:
        sys.exit("N8N_ARTICLE_URL and N8N_KEY are required")
    count = max(1, min(80, int(os.environ.get("COUNT") or 40)))
    cap = float(os.environ.get("RUN_MAX_USD") or 10)
    dry = os.environ.get("DRY") == "1"
    data = json.load(open(QUEUE, encoding="utf-8"))
    merge_topics(data, os.environ.get("N8N_TOPICS_URL", ""), key)
    todo = sorted((q for q in data["items"] if q.get("status") == "todo"), key=lambda q: q.get("order", 9999))
    spent, tried, published, review, lines = 0.0, 0, [], [], []
    for q in todo:
        if tried >= count or spent >= cap:
            break
        dest = os.path.join(ROOT, "articles", q["slug"])
        if os.path.exists(dest):
            q.update(status="exists", note=TODAY.isoformat())
            continue
        tried += 1
        r = call(url, key, {"item": q, "own_site_live": own_live(q), "related": related(q)})
        spent += float(r.get("usd") or 0)
        if not r.get("ok") or not all(r.get(k) for k in ("title", "description", "h1", "body_html")):
            err = str(r.get("error", "missing fields"))
            lines.append("- %s: n8n error, %s" % (q["slug"], err[:200]))
            if "budget_cap" in err:
                lines.append("- stopped: today's Claude cap is used up")
                break
            continue
        page = fill(q, r)
        tmp = os.path.join(REVIEW, q["slug"])
        os.makedirs(REVIEW, exist_ok=True)
        open(tmp, "w", encoding="utf-8").write(page)
        ok, why = gate(tmp)
        if ok and not dry:
            shutil.move(tmp, dest)
            q.update(status="published %s" % TODAY.isoformat(), title=r["title"])
            published.append(q["slug"])
            lines.append("- %s: published" % q["slug"])
        elif ok:
            lines.append("- %s: passed the gate (dry run, page kept for reading)" % q["slug"])
        else:
            if not dry:
                q.update(status="review", note="; ".join(why)[:300])
            review.append(q["slug"])
            lines.append("- %s: gate failed, %s" % (q["slug"], "; ".join(why)[:300]))
    summary = "n8n articles %s: tried %d, published %d, to review %d, Claude cost about $%.2f%s" % (
        TODAY.isoformat(), tried, len(published), len(review), spent, " (dry run)" if dry else "")
    print(summary)
    print("\n".join(lines))
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a") as f:
        f.write(summary + "\n\n" + "\n".join(lines) + "\n")
    if dry:
        return
    data["updated"] = TODAY.isoformat()
    json.dump(data, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    new_log = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8") as f:
        if new_log:
            f.write("# n8n new articles log\n\nOne block per run. Written by tools/n8n_articles.py.\n")
        f.write("\n## %s\n%s\n%s\n" % (TODAY.isoformat(), summary, "\n".join(lines)))
    with open(os.path.join(ROOT, ".n8n-articles-summary.txt"), "w") as f:
        f.write(summary + "\n\n" + "\n".join(lines) + "\n")
    print("PUBLISHED=%d" % len(published))


if __name__ == "__main__":
    main()
