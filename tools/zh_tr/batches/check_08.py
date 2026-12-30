# -*- coding: utf-8 -*-
import json, io, re

IN = r"G:\handcut-landing\tools\zh_tr\batches\in_08.json"
OUT = r"G:\handcut-landing\tools\zh_tr\batches\out_08.json"

src = json.load(io.open(IN, encoding="utf-8"))
out = json.load(io.open(OUT, encoding="utf-8"))

s_in, s_out = src["strings"], out["strings"]
p_in, p_out = src["pages"], out["pages"]

print("strings in/out:", len(s_in), len(s_out))
print("len equal:", len(s_in) == len(s_out))
print("missing keys:", set(s_in) - set(s_out))
print("extra keys:", set(s_out) - set(s_in))
print("empty translations:", [k for k, v in s_out.items() if not str(v).strip()])
print("untranslated (identical ascii-only):", [k for k, v in s_out.items() if k == v])
print("pages key set equal:", set(p_in) == set(p_out))
print("pages empty:", [k for k, v in p_out.items() if not v["title"].strip() or not v["desc"].strip()])

ENT = re.compile(r"&[a-zA-Z]+;|&#\d+;")
bad_ent = []
for k in s_in:
    a = sorted(ENT.findall(k)); b = sorted(ENT.findall(s_out[k]))
    if a != b:
        bad_ent.append((k[:70], a, b))
print("entity mismatches in strings:", len(bad_ent))
for x in bad_ent: print("   ", x)

bad_p = []
for slug in p_in:
    for f in ("title", "desc"):
        a = sorted(ENT.findall(p_in[slug][f])); b = sorted(ENT.findall(p_out[slug][f]))
        if a != b: bad_p.append((slug, f, a, b))
print("entity mismatches in pages:", len(bad_p))
for x in bad_p: print("   ", x)

# leftover latin words check (non brand)
BRANDS = ["Art Mosaic Factory", "Foshan E-Tile Building Material Co., Ltd.", "WhatsApp", "FF&amp;E", "OEM", "FOB", "CIF", "USD", "EUR", "RMB", "smalti", "roundel", "medallion"]
leftover = {}
for k, v in s_out.items():
    t = v
    for b in BRANDS: t = t.replace(b, "")
    hits = re.findall(r"[A-Za-z]{2,}", t)
    if hits: leftover[k[:60]] = hits
print("strings with leftover latin words:", len(leftover))
for k, v in leftover.items(): print("   ", k, v)

pl = {}
for slug, d in p_out.items():
    for f, v in d.items():
        t = v
        for b in BRANDS: t = t.replace(b, "")
        hits = re.findall(r"[A-Za-z]{2,}", t)
        if hits: pl[(slug, f)] = hits
print("pages with leftover latin words:", len(pl))
for k, v in pl.items(): print("   ", k, v)

# digit preservation spot check
print("sample 3 entries:")
for k in list(s_out)[:3]: print("  EN:", k[:70], "\n  ZH:", s_out[k][:90])
