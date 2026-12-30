# -*- coding: utf-8 -*-
import json, sys, re, os
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trans_13 import T, PAGES

base = os.path.dirname(os.path.abspath(__file__))
inp = json.load(open(os.path.join(base, "in_13.json"), encoding="utf-8"))
strings = inp["strings"]

assert len(T) == len(strings), (len(T), len(strings))

# duplicate english keys?
dups = [k for k, c in Counter(strings).items() if c > 1]
assert not dups, dups

mapping = {}
for k, v in zip(strings, T):
    mapping[k] = v

out = {"strings": mapping, "pages": PAGES}
with open(os.path.join(base, "out_13.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# ---- self check ----
chk = json.load(open(os.path.join(base, "out_13.json"), encoding="utf-8"))
src = set(strings)
dst = set(chk["strings"].keys())
print("strings in:", len(strings), "out:", len(chk["strings"]))
print("len equal:", len(strings) == len(chk["strings"]))
print("missing:", src - dst)
print("extra:", dst - src)
empty = [k for k, v in chk["strings"].items() if not str(v).strip()]
print("empty translations:", empty)
print("pages keys equal:", set(inp["pages"]) == set(chk["pages"]))
for slug in inp["pages"]:
    for f in ("title", "desc"):
        assert chk["pages"][slug][f].strip(), (slug, f)
print("pages non-empty: ok")

# entity check
ents = ["&amp;", "&mdash;", "&nbsp;", "&times;", "&sup2;", "&rsquo;", "&ndash;", "&middot;", "&rarr;"]
bad = []
for k, v in chk["strings"].items():
    for e in ents:
        if k.count(e) != v.count(e):
            bad.append((e, k[:60], v[:60]))
print("entity count mismatches:", bad)
print("total entities in source:", {e: sum(k.count(e) for k in strings) for e in ents})
# leftover english (latin letters) check
lat = re.compile(r"[A-Za-z]{3,}")
leftovers = sorted({m for v in chk["strings"].values() for m in lat.findall(v)})
print("latin tokens in output:", leftovers)
