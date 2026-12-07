# -*- coding: utf-8 -*-
"""SERP baseline ("backtest") for the artmosaicfactory.com keyword set.

For every client keyword it records whether artmosaicfactory.com ranks in Bing
top 20, at what position, and who occupies the top 10 (competition profile).
Bing is used because it answers plain HTTP without an API key and also powers
DuckDuckGo / Yahoo. Google is not scraped (captcha + ToS) - read it in GSC.

Output: reports/serp_backtest.json
"""
import io, json, re, sys, time, random, os
import urllib.request, urllib.error
from bs4 import BeautifulSoup

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
OUR = "artmosaicfactory.com"

KEYWORDS = [
    ("core", "art mosaic"), ("core", "mosaic art"), ("core", "mosaic factory"),
    ("core", "mosaic tile"), ("core", "art mosaic tile"),
    ("material", "glass mosaic"), ("material", "marble mosaic"), ("material", "stone mosaic"),
    ("material", "natural stone mosaic"), ("material", "ceramic mosaic"),
    ("material", "porcelain mosaic"), ("material", "smalti mosaic"),
    ("material", "recycled glass mosaic"), ("material", "shell mosaic"),
    ("material", "metal mosaic"),
    ("form", "mosaic mural"), ("form", "mosaic artwork"), ("form", "mosaic wall art"),
    ("form", "mosaic medallion"), ("form", "custom mosaic"), ("form", "handmade mosaic"),
    ("form", "hand cut mosaic"), ("form", "mosaic pattern"), ("form", "mosaic picture"),
    ("form", "mosaic panel"), ("form", "pool mosaic"), ("form", "3d mosaic tile"),
    ("form", "hexagon mosaic"), ("form", "kitkat mosaic"), ("form", "penny round mosaic"),
    ("application", "bathroom mosaic"), ("application", "kitchen backsplash mosaic"),
    ("application", "swimming pool mosaic"), ("application", "wall mosaic"),
    ("application", "floor mosaic"), ("application", "hotel mosaic decoration"),
    ("application", "villa mosaic wall"), ("application", "spa mosaic"),
    ("application", "feature wall mosaic"),
    ("commercial", "custom mosaic design"), ("commercial", "bespoke mosaic art"),
    ("commercial", "mosaic tile manufacturer"), ("commercial", "mosaic supplier"),
    ("commercial", "mosaic tile factory"), ("commercial", "handmade mosaic mural"),
    ("commercial", "mosaic art for sale"),
    ("longtail", "custom marble mosaic mural"), ("longtail", "glass mosaic wall art"),
    ("longtail", "handmade mosaic artwork for hotel"),
    ("longtail", "swimming pool glass mosaic tile"),
    ("longtail", "decorative stone mosaic medallion"),
]

HARD = {"amazon.", "etsy.", "ebay.", "alibaba.", "aliexpress.", "wayfair.", "homedepot.",
        "lowes.", "houzz.", "pinterest.", "instagram.", "facebook.", "youtube.", "tiktok.",
        "wikipedia.", "yelp.", "tripadvisor.", "indiamart.", "made-in-china.", "globalsources.",
        "walmart.", "overstock.", "build.com", "toppstiles", "wallsandfloors", "homeadvisor"}
SOFT = {".edu", ".gov", "blogspot", "medium.com"}


def fetch(url, tries=3):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept": "text/html,application/xhtml+xml",
                "Accept-Language": "en-US,en;q=0.9"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:
            if t == tries - 1:
                sys.stderr.write("FETCH FAIL %s %s\n" % (url, e))
                return ""
            time.sleep(2 + t * 2)


def parse_bing(html):
    soup = BeautifulSoup(html, "html.parser")
    out = []
    for i, li in enumerate(soup.select("li.b_algo"), 1):
        cite = li.select_one("cite")
        a = li.select_one("h2 a")
        domain = cite.get_text(" ", strip=True).split(" ")[0] if cite else ""
        if not domain and a:
            m = re.match(r"https?://([^/]+)", a.get("href", ""))
            domain = m.group(1) if m else ""
        domain = re.sub(r"^www\.", "", domain).lower().strip("/")
        out.append((i, domain, (a.get_text(" ", strip=True) if a else "")[:120]))
    return out


def classify(domain):
    d = domain.lower()
    if any(h in d for h in HARD):
        return "hard"
    if any(s in d for s in SOFT):
        return "ugc"
    return "specialist"


def main():
    results = []
    for i, (group, kw) in enumerate(KEYWORDS, 1):
        rows, seen = [], set()
        for first in (1, 11):
            q = kw.replace(" ", "+")
            html = fetch("https://www.bing.com/search?q=%s&first=%d&count=10&setlang=en&cc=US" % (q, first))
            for _pos, dom, title in parse_bing(html):
                if dom and dom not in seen:
                    seen.add(dom)
                    rows.append({"domain": dom, "title": title})
            time.sleep(1.0 + random.random())
        pos = next((n for n, r in enumerate(rows, 1) if OUR in r["domain"]), None)
        results.append({
            "group": group, "keyword": kw, "our_position": pos, "top": rows[:20],
            "hard_top10": sum(1 for r in rows[:10] if classify(r["domain"]) == "hard"),
            "specialist_top10": sum(1 for r in rows[:10] if classify(r["domain"]) == "specialist"),
            "got_results": len(rows)})
        print("[%2d/%d] %-38s pos=%-4s top=%d" % (i, len(KEYWORDS), kw, pos if pos else "-", len(rows)), flush=True)
        if i % 10 == 0:
            _save(results)

    out = _save(results)
    print("saved", out, len(results), "keywords")


def _save(results):
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = os.path.join(root, "reports", "serp_backtest.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, "w", encoding="utf-8").write(json.dumps(
        {"engine": "bing", "market": "US/en", "our_domain": OUR,
         "collected": time.strftime("%Y-%m-%d %H:%M"), "results": results},
        ensure_ascii=False, indent=1))
    return out


if __name__ == "__main__":
    main()
