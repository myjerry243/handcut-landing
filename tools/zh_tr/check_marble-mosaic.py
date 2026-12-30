# -*- coding: utf-8 -*-
import json, io, re, collections

SRC = r'G:\handcut-landing\tools\zh_tr\src_marble-mosaic.txt'
OUT = r'G:\handcut-landing\tools\zh_tr\marble-mosaic.json'

obj = json.load(io.open(OUT, 'r', encoding='utf-8'))
print('json.load OK; top keys =', list(obj.keys()))
text = obj['text']
print('title =', obj['title'])
print('desc  =', obj['desc'])
print('len(text) =', len(text))

with io.open(SRC, 'r', encoding='utf-8') as f:
    lines = f.read().split('\n')

srclines = [l for l in lines if l.strip() != '']
print('non-empty src lines =', len(srclines))

uncovered = [l for l in srclines if l not in text]
print('\n--- 未覆盖行 (%d) ---' % len(uncovered))
for l in uncovered:
    print(repr(l))

extra = [k for k in text if k not in srclines]
print('\n--- 不在 src 中的 key (%d) ---' % len(extra))
for k in extra:
    print(repr(k))

# key 逐字符一致性
print('\n--- key 精确匹配检查 ---')
for k in text:
    if k not in srclines:
        print('KEY NOT EXACT:', repr(k))
print('done')

# 实体保留检查
ent = re.compile(r'&(?:[a-zA-Z][a-zA-Z0-9]*|#\d+);')
print('\n--- 实体保留检查 ---')
bad = 0
for k, v in text.items():
    ek, ev = collections.Counter(ent.findall(k)), collections.Counter(ent.findall(v))
    if ek != ev:
        bad += 1
        print('MISMATCH key=%r\n   key ents=%s value ents=%s' % (k, dict(ek), dict(ev)))
print('entity mismatches =', bad)

# 空译文检查
print('\n--- 空译文检查 ---')
print([k for k, v in text.items() if not v.strip()] or 'none')

# 重复 key 检查 / 顺序覆盖
print('\n--- 译文行数统计 ---')
print('chars in all values:', sum(len(v) for v in text.values()))
