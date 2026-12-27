#!/usr/bin/env python3
"""文字・アイコンと背景のコントラスト比を調べる。

色から:   contrast_check.py --pair "本文:#3C3C43:#FFFFFF" --pair "期限:#FF9500:#FFFFFF:large"
一覧から: contrast_check.py --json colors.json
          [{"name":"期限","fg":"#FF9500","bg":"#FFFFFF","kind":"text|large|icon"}]
画面から: contrast_check.py --image home.png --box 280,490,360,530 [--box ...] [--kind large]
          （x1,y1,x2,y2。文字1か所だけを囲む。文字の縁はぼけるので推定値。Pillowが必要）

基準: text 4.5以上（17pt以下）、large 3以上（18pt以上または太字）、icon 3以上。
1つでも下回れば終了コード1。
"""
import argparse, collections, json, re, sys

NEED = {"text": 4.5, "large": 3.0, "icon": 3.0}

def rgb(s):
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", s.strip())
    if not m:
        sys.exit(f"色は #RRGGBB で書く: {s}（半透明の色は、背景に重ねた後の色にする）")
    return tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))

def lum(c):
    v = [x / 255 for x in c]
    v = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]

def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)

def sample(im, box):
    d = im.crop(box).tobytes()
    px = [tuple(d[i:i + 3]) for i in range(0, len(d), 3)]
    if not px:
        sys.exit(f"範囲が空です: {box}")
    q = collections.Counter(tuple(v // 8 for v in p) for p in px)
    def mean(k):
        g = [p for p in px if tuple(v // 8 for v in p) == k]
        return tuple(round(sum(c) / len(g)) for c in zip(*g))
    bg = mean(q.most_common(1)[0][0])
    # 背景から離れた色のうち、文字の芯とみなせる量があるもの
    cand = [k for k, n in q.items() if n >= max(3, len(px) * 0.004)]
    fg = max((mean(k) for k in cand), key=lambda c: ratio(c, bg))
    return fg, bg

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pair", action="append", default=[])
    ap.add_argument("--json")
    ap.add_argument("--image")
    ap.add_argument("--box", action="append", default=[])
    ap.add_argument("--kind", choices=NEED, default="text")
    a = ap.parse_args()
    rows = []
    for p in a.pair:
        x = p.split(":")
        if len(x) not in (3, 4) or (len(x) == 4 and x[3] not in NEED):
            sys.exit(f"--pair は 名前:文字色:背景色[:text|large|icon]: {p}")
        rows.append((x[0], rgb(x[1]), rgb(x[2]), x[3] if len(x) == 4 else a.kind))
    if a.json:
        for d in json.load(open(a.json, encoding="utf-8")):
            k = d.get("kind", a.kind)
            if k not in NEED:
                sys.exit(f"kind は text / large / icon: {k}")
            rows.append((d["name"], rgb(d["fg"]), rgb(d["bg"]), k))
    if a.image:
        from PIL import Image
        im = Image.open(a.image).convert("RGB")
        for b in a.box or sys.exit("--image には --box が必要"):
            box = tuple(int(v) for v in b.split(","))
            fg, bg = sample(im, box)
            rows.append((f"画像 {b}", fg, bg, a.kind))
    if not rows:
        ap.error("--pair、--json、--image のどれかを指定する")
    bad = 0
    for n, f, b, k in rows:
        r = ratio(f, b)
        ok = r >= NEED[k]          # 丸めずに判定する
        bad += not ok
        print(f"{'OK ' if ok else 'NG '} {int(r * 100) / 100:5.2f}:1（{NEED[k]}以上） {n}  #{'%02X%02X%02X' % f} / #{'%02X%02X%02X' % b}")
    print(f"{len(rows)}組中 {bad}組が基準未満")
    return bool(bad)

if __name__ == "__main__":
    sys.exit(main())
