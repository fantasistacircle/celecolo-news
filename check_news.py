# お知らせの板（CelestineNewsBoard.cs の ShowRaw・Format）と同じ読み方で news.txt を確かめる。
# 板の決まり: 言語は [ja][ko][en][zh] の行で分ける。各言語で最初の「■」の行から後ろは右の小さな枠（更新予定だけ）。
# 左の枠の見出しは「# 」で書く。左の枠は 3000 字・80 行で切れる（古い更新が切れるのはよい）。
import io, sys
SIDE = {'ja': '更新予定', 'ko': '업데이트 예정', 'en': 'Upcoming', 'zh': '預定更新'}
t = io.open('news.txt', encoding='utf-8').read().replace('\r\n', '\n')
blocks, cur = {}, None
for line in t.split('\n'):
    k = line.strip()
    if k in ('[ja]', '[ko]', '[en]', '[zh]'): cur = k[1:-1]; blocks[cur] = []; continue
    if cur: blocks[cur].append(line.strip())
bad = []
for lang in ('ja', 'ko', 'en', 'zh'):
    if lang not in blocks: bad.append(f'[{lang}] が無い'); continue
    ls = blocks[lang]
    first = next((x for x in ls if x), '')
    if first.startswith('■') or first.startswith('# '): bad.append(f'[{lang}] 最初の行が日付でない: {first}')
    idx = [i for i, x in enumerate(ls) if x.startswith('■')]
    for i in idx:
        if ls[i][1:].strip() != SIDE[lang]: bad.append(f'[{lang}] 「{ls[i]}」が右の小さな枠へ流れる（左の見出しは「# 」で書く。■ は {SIDE[lang]} だけ）')
    if len(idx) > 1: bad.append(f'[{lang}] ■ が {len(idx)} 個ある（1 個まで）')
    main = ls[:idx[0]] if idx else ls
    top = '\n'.join(main).strip()
    # 一番新しい更新（最初の空行まで）は左の枠で切れてはいけない
    newest = top.split('\n\n')[0]
    if len(newest) > 3000 or newest.count('\n') + 1 > 80: bad.append(f'[{lang}] 一番新しい更新が板の上限（3000 字・80 行）を越える')
    print(f'[{lang}] 左 {len(top)} 字 / 一番新しい更新 {newest.count(chr(10))+1} 行 / 右の枠 {"あり" if idx else "なし"}')
if bad:
    print('NEWS_BAD'); [print(' -', b) for b in bad]; sys.exit(1)
print('NEWS_OK')
