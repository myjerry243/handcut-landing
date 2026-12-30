# -*- coding: utf-8 -*-
import json, io, re, collections

with io.open("in_06.json", encoding="utf-8") as f: inp = json.load(f)
with io.open("out_06.json", encoding="utf-8") as f: out = json.load(f)

ENT = re.compile(r"&(?:amp|mdash|nbsp|times|sup2|rsquo|ndash|middot|rarr);")
NUM = re.compile(r"\d+(?:\.\d+)?")

bad_ent, bad_num = [], []
for k, v in out["strings"].items():
    ci = collections.Counter(ENT.findall(k))
    co = collections.Counter(ENT.findall(v))
    if ci != co:
        bad_ent.append((k, dict(ci), dict(co), v))
    ni = collections.Counter(NUM.findall(k))
    no = collections.Counter(NUM.findall(v))
    if ni != no:
        bad_num.append((k, dict(ni), dict(no)))

print("entity mismatches:", len(bad_ent))
for b in bad_ent: print("  ", b)
print("number mismatches:", len(bad_num))
for b in bad_num: print("  ", b[0][:80], "|in", b[1], "|out", b[2])

# page entity/number check
for slug, d in inp["pages"].items():
    for fld, s in d.items():
        print("page", slug, fld, "entities:", ENT.findall(s), "nums:", NUM.findall(s),
              "->", ENT.findall(out["pages"][slug][fld]), NUM.findall(out["pages"][slug][fld]))
