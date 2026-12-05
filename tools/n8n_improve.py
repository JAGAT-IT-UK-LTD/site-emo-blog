#!/usr/bin/env python3
"""Nightly article improvement through R's n8n (Claude credit, daily cap). Standard library only.

Run by .github/workflows/emo-n8n-improve.yml. Env:
  N8N_IMPROVE_URL   n8n endpoint for one article (POST JSON)
  N8N_KEY           shared key, sent as header x-jagat-key
  COUNT             articles to try tonight (default 15, max 20)
  NIGHT_MAX_USD     stop when tonight's Claude cost passes this (default 2.5)
  DRY               "1" = call n8n and validate, but write nothing

Rules (R, 5 Dec 2026): keep URLs, slugs, canonicals and links; never add a figure,
person, quote or case study; never touch the Published, Updated or Figures checked
line, JSON-LD dates or sitemap lastmod. Every answer is checked here before it is
written; a failed check leaves the article as it was.
"""
import collections
import html
import json
import os
import re
import sys
import urllib.request
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "data", "n8n-improve-queue.json")
LOG = os.path.join(ROOT, "docs", "N8N-IMPROVE-LOG.md")
TODAY = date.today().isoformat()
DASHES = ("\u2014", "\u2013")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def mark(name, s):
    m = re.search(r"<!--emo:%s-->(.*?)<!--/emo:%s-->" % (name, name), s, re.S)
    return m.group(1) if m else None


def put(name, s, content):
    return re.sub(r"(<!--emo:%s-->)(.*?)(<!--/emo:%s-->)" % (name, name), lambda m: m.group(1) + content + m.group(3), s, count=1, flags=re.S)


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s or ""))


def numbers(s):
    return set(n.rstrip(".,") for n in re.findall(r"\d[\d,.]*", text(s)))


def meta_get(meta, attr, key):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(key)), meta)
    return html.unescape(m.group(1)) if m else ""


def meta_set(meta, attr, key, value):
    v = html.escape(value, quote=True)
    return re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)), lambda m: m.group(1) + v + m.group(2), meta, count=1)


def validate(old, new):
    p = []
    if not 30 <= len(new["title"]) <= 65:
        p.append("title length %d" % len(new["title"]))
    if not 120 <= len(new["description"]) <= 165:
        p.append("description length %d" % len(new["description"]))
    ob, nb = old["body_html"], new["body_html"]
    if collections.Counter(re.findall(r'href="([^"]*)"', ob)) != collections.Counter(re.findall(r'href="([^"]*)"', nb)):
        p.append("links changed")
    if collections.Counter(re.findall(r'rel="([^"]*)"', ob)) != collections.Counter(re.findall(r'rel="([^"]*)"', nb)):
        p.append("rel values changed")
    if collections.Counter(re.findall(r'<img [^>]*src="([^"]*)"', ob)) != collections.Counter(re.findall(r'<img [^>]*src="([^"]*)"', nb)):
        p.append("images changed")
    if nb.count("<table") != ob.count("<table"):
        p.append("tables changed")
    wo, wn = len(text(ob).split()), len(text(nb).split())
    if wn < 0.85 * wo:
        p.append("body shrank %d to %d words" % (wo, wn))
    old_all = " ".join([old["title"], old["description"], old["h1"], old["sf"], ob])
    new_all = " ".join([new["title"], new["description"], new["h1"], new["sf"], nb])
    added = sorted(numbers(new_all) - numbers(old_all))
    if added:
        p.append("new figures " + ", ".join(added[:8]))
    if sum(text(new_all).count(d) for d in DASHES) > sum(text(old_all).count(d) for d in DASHES):
        p.append("new dashes")
    if text(new_all).count(" - ") > text(old_all).count(" - "):
        p.append("new spaced hyphens")
    if len(EMOJI.findall(new_all)) > len(EMOJI.findall(old_all)):
        p.append("emoji")
    if nb.count("<div") != nb.count("</div>") or nb.count("<p") < nb.count("</p>") - 2:
        p.append("unbalanced html")
    return p


def call(url, key, payload):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"content-type": "application/json", "x-jagat-key": key})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=600).read())
    except Exception as e:  # network, 4xx, 5xx
        body = getattr(e, "read", lambda: b"")()
        try:
            return json.loads(body)
        except Exception:
            return {"ok": False, "error": "request failed: %s" % e}


def main():
    url, key = os.environ.get("N8N_IMPROVE_URL", ""), os.environ.get("N8N_KEY", "").strip()
    if not url or not key:
        sys.exit("N8N_IMPROVE_URL and N8N_KEY are required")
    count = max(1, min(20, int(os.environ.get("COUNT") or 15)))
    cap = float(os.environ.get("NIGHT_MAX_USD") or 2.5)
    dry = os.environ.get("DRY") == "1"
    data = json.load(open(QUEUE, encoding="utf-8"))
    todo = [q for q in data["items"] if q["status"] == "todo"]
    spent, tried, lines = 0.0, 0, []
    improved, unchanged, failed = [], [], []
    for q in todo:
        if tried >= count or spent >= cap:
            break
        rel = os.path.join(ROOT, "articles", q["slug"])
        if not os.path.exists(rel):
            q["status"], q["note"] = "missing", TODAY
            continue
        s = open(rel, encoding="utf-8").read()
        meta, h1, sf, body = mark("meta", s), mark("h1", s), mark("sf", s), mark("body", s)
        if None in (meta, h1, sf, body):
            q["status"], q["note"] = "skipped", "no design markers"
            continue
        old = {"slug": q["slug"], "title": html.unescape(re.search(r"<title>(.*?)</title>", meta, re.S).group(1)),
               "description": meta_get(meta, "name", "description"), "h1": h1, "sf": sf, "body_html": body}
        tried += 1
        r = call(url, key, old)
        spent += float(r.get("usd") or 0)
        if not r.get("ok"):
            err = str(r.get("error", ""))
            lines.append("- %s: n8n error, %s" % (q["slug"], err[:200]))
            if "budget_cap" in err:
                lines.append("- stopped: today's Claude cap is used up")
                break
            continue
        if not r.get("changed"):
            unchanged.append(q["slug"])
            if not dry:
                q.update(status="unchanged", done=TODAY)
            continue
        new = {k: str(r.get(k) or "") for k in ("title", "description", "h1", "sf", "body_html")}
        probs = validate(old, new)
        if probs:
            failed.append(q["slug"])
            lines.append("- %s: answer rejected, %s" % (q["slug"], "; ".join(probs)))
            if not dry:
                q.update(status="rejected", done=TODAY, note="; ".join(probs)[:300])
            continue
        if not dry:
            m = meta
            m = re.sub(r"<title>.*?</title>", lambda _: "<title>%s</title>" % html.escape(new["title"], quote=False), m, count=1, flags=re.S)
            m = meta_set(m, "name", "description", new["description"])
            m = meta_set(m, "property", "og:title", new["title"])
            m = meta_set(m, "property", "og:description", new["description"])
            m = meta_set(m, "name", "twitter:title", new["title"])
            m = meta_set(m, "name", "twitter:description", new["description"])
            s2 = put("meta", s, m)
            s2 = put("h1", s2, new["h1"])
            s2 = put("sf", s2, new["sf"])
            s2 = put("body", s2, new["body_html"])
            open(rel, "w", encoding="utf-8").write(s2)
            q.update(status="done", done=TODAY, notes=[str(n)[:200] for n in (r.get("change_notes") or [])][:6])
            if r.get("needs_fact_check"):
                q["needs_fact_check"] = [str(n)[:200] for n in r["needs_fact_check"]][:6]
        improved.append(q["slug"])
        lines.append("- %s: improved. %s" % (q["slug"], " ".join(str(n) for n in (r.get("change_notes") or [])[:3])[:300]))
    summary = "n8n nightly improve %s: tried %d, improved %d, unchanged %d, rejected %d, Claude cost about $%.2f%s" % (
        TODAY, tried, len(improved), len(unchanged), len(failed), spent, " (dry run)" if dry else "")
    print(summary)
    print("\n".join(lines))
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a") as f:
        f.write(summary + "\n\n" + "\n".join(lines) + "\n")
    if dry:
        return
    data["updated"] = TODAY
    json.dump(data, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    new_log = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8") as f:
        if new_log:
            f.write("# n8n nightly improve log\n\nOne block per night. Written by tools/n8n_improve.py.\n")
        f.write("\n## %s\n%s\n%s\n" % (TODAY, summary, "\n".join(lines)))
    with open(os.path.join(ROOT, ".n8n-improve-summary.txt"), "w") as f:
        f.write(summary + "\n\n" + "\n".join(lines) + "\n")
    print("IMPROVED=%d" % len(improved))


if __name__ == "__main__":
    main()
