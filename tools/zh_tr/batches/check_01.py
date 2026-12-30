# -*- coding: utf-8 -*-
import io, json, re

IN = r'G:\handcut-landing\tools\zh_tr\batches\in_01.json'
OUT = r'G:\handcut-landing\tools\zh_tr\batches\out_01.json'

i = json.load(io.open(IN, encoding='utf-8'))
o = json.load(io.open(OUT, encoding='utf-8'))

print('in strings :', len(i['strings']))
print('out strings:', len(o['strings']))
print('count equal:', len(i['strings']) == len(o['strings']))

miss = sorted(set(i['strings']) - set(o['strings']))
extra = sorted(set(o['strings']) - set(i['strings']))
print('missing keys:', len(miss), miss[:5])
print('extra keys  :', len(extra), extra[:5])

empty = [k for k, v in o['strings'].items() if not isinstance(v, str) or not v.strip()]
print('empty translations:', len(empty), empty)
notr = [k for k, v in o['strings'].items() if v == k and re.search(r'[A-Za-z]{4,}', k) and not re.fullmatch(r'[\s\W]*|[A-Za-z0-9 .&;+#/-]*', k)]
print('suspicious untranslated:', notr)

# pages
print('in page keys :', sorted(i['pages']))
print('out page keys:', sorted(o['pages']))
print('pages keys match:', set(i['pages']) == set(o['pages']))
for slug in i['pages']:
    for f in ('title', 'desc'):
        assert o['pages'][slug].get(f, '').strip(), (slug, f)

# html entity parity check
ent = re.compile(r'&(?:amp|mdash|nbsp|times|sup2|rsquo|ndash|middot|rarr);')
bad = []
for k, v in o['strings'].items():
    if sorted(ent.findall(k)) != sorted(ent.findall(v)):
        bad.append((k, v, ent.findall(k), ent.findall(v)))
print('entity mismatch entries:', len(bad))
for b in bad[:10]:
    print('  EN:', repr(b[0]))
    print('  ZH:', repr(b[1]))
    print('  ', b[2], '->', b[3])

print('OK' if not (miss or extra or empty) else 'CHECK FAILED')
