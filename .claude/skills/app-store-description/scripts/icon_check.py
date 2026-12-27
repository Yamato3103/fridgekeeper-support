#!/usr/bin/env python3
"""アイコンを、小さくした見え方と競合との並びで確かめる（Pillowが必要: pip install pillow）。

python3 icon_check.py icon.png --search "冷蔵庫管理アプリ" --out icon_check.png
python3 icon_check.py 今.png 案A.png 案B.png --search "冷蔵庫管理アプリ"
上段: 案ごとに 180 / 120 / 60 / 40px、明るい背景・暗い背景・白黒。下段: 検索上位の競合に混ぜた並び。
「近い競合」は色の並びの近さ（0=同じ）。20未満なら並べて目で確かめる。背景が白どうしだと近く出やすく、形や意味の似方は測れない。
iOSのダーク・色付き・クリア表示は再現しない（白黒で形が残るかまで）。Icon Composerか実機で確かめる。
数値は目安。人が見て、何の絵か・何のアプリかが40pxで分かるかを最後に決める。
"""
import argparse
import colorsys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

from design_common import download, font, open_image, rounded, search_apps


NEAR = 20  # 同じ分野の最も近い相手までの距離は、中央値で17〜23だった


def hue_name(rgb):
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    h *= 360
    if v < 0.25:
        return "黒"
    if s < 0.12:
        return "白・淡い灰" if v > 0.85 else "灰"
    if s < 0.25 and v > 0.85:
        return "淡い色"
    for limit, name in ((15, "赤・ピンク"), (65, "オレンジ・黄"), (165, "緑"), (200, "水色・青緑"), (250, "青"), (310, "紫")):
        if h < limit:
            return name
    return "赤・ピンク"


def edge_color(im):
    """背景色。角の丸みを避け、左右の端の色から取る"""
    small = im.convert("RGB").resize((64, 64), Image.LANCZOS)
    px = [small.getpixel((x, y)) for y in range(12, 52) for x in (3, 60)]
    return tuple(sorted(c)[len(px) // 2] for c in zip(*px))


def color_count(im):
    """面積2%以上を占める、おおまかな色の数"""
    q = im.convert("RGB").resize((128, 128), Image.LANCZOS).quantize(24).convert("RGB")
    count = {}
    for n, c in q.getcolors(128 * 128):
        key = tuple(v // 48 for v in c)
        count[key] = count.get(key, 0) + n
    return sum(n > 128 * 128 * 0.02 for n in count.values())


def luminance(rgb):
    v = [c / 255 / 12.92 if c / 255 <= 0.03928 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def subject_contrast(im):
    """主役（同じ行の左右の端と色が違う部分）と背景の明暗比の中央値。主役が見つからなければNone"""
    small = im.convert("RGB").resize((96, 96), Image.LANCZOS)
    ratios = []
    for y in range(8, 88):
        edge = [small.getpixel((x, y)) for x in (3, 4, 91, 92)]
        back = tuple(sorted(c)[2] for c in zip(*edge))
        for x in range(8, 88):
            c = small.getpixel((x, y))
            if sum((a - b) ** 2 for a, b in zip(c, back)) ** 0.5 > 56:
                a, b = sorted((luminance(c), luminance(back)))
                ratios.append((b + 0.05) / (a + 0.05))
    return sorted(ratios)[len(ratios) // 2] if len(ratios) > 60 else None


def color_layout(im):
    """16×16に縮めた色の並び（Lab）。似たアイコンを探すために使う"""
    small = im.convert("RGB").resize((16, 16), Image.BOX).convert("LAB")
    return [small.getpixel((x, y)) for y in range(16) for x in range(16)]


def layout_distance(a, b):
    # PillowのLabは a・b が0〜255の循環した値なので、差を -128〜127 に直す
    wrap = lambda d: (d + 128) % 256 - 128
    return sum(
        ((0.39 * (p[0] - q[0])) ** 2 + wrap(p[1] - q[1]) ** 2 + wrap(p[2] - q[2]) ** 2) ** 0.5 for p, q in zip(a, b)
    ) / len(a)


def framed(im, size):
    """角を丸め、白いアイコンが白地で消えないように細い枠を付ける（App Storeの見え方に合わせる）"""
    v = rounded(im.resize((size, size), Image.LANCZOS), size * 0.225)
    ImageDraw.Draw(v).rounded_rectangle((0, 0, size - 1, size - 1), size * 0.225, outline="#D8D8DC")
    return v


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("icons", nargs="+")
    p.add_argument("--search", help="競合と並べる検索語")
    p.add_argument("--app", help="自分のアプリID（競合から除く）")
    p.add_argument("--country", default="jp")
    p.add_argument("--out", default="icon_check.png")
    a = p.parse_args()
    sizes = (180, 120, 60, 40)
    icons = []
    for path in a.icons:
        raw = open_image(path)
        notes = []
        if raw.size != (1024, 1024):
            notes.append(f"寸法が{raw.width}×{raw.height}（提出用は1024×1024）")
        if "A" in raw.getbands() and raw.getchannel("A").getextrema()[0] < 255:
            notes.append("透明な部分がある（提出用は不可）")
        # 透明部分は黒でなく白に重ねて見る
        im = raw.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
        n = color_count(im)
        if n >= 8:
            notes.append("色が多い（8色以上は、伸びていないアプリに多い）")
        contrast = subject_contrast(im)
        if contrast is None:
            notes.append("背景と違う色の主役が見つからない（写真や全面の絵なら、目で見て判断）")
        elif contrast < 2:
            notes.append("主役と背景の明るさが近い（白黒・色付き表示で形が消えやすい）")
        shown = "-" if contrast is None else f"{contrast:.1f}倍"
        print(f"{Path(path).name}: 背景 {hue_name(edge_color(im))} / おおまかな色数 {n} / 主役と背景の明暗差 {shown}" + "".join(f"\n  注意: {x}" for x in notes))
        icons.append((Path(path).stem, im))

    apps = search_apps(a.search, 11, a.country, a.app) if a.search else []
    with ThreadPoolExecutor(6) as pool:
        rivals = [(x, im) for x, im in zip(apps, pool.map(lambda x: download(x["artworkUrl512"], "256x256"), apps)) if im]
    for name, im in icons:
        if rivals:
            mine = color_layout(im)
            near = sorted((layout_distance(mine, color_layout(i)), x["trackName"][:16]) for x, i in rivals)[:3]
            warn = "  ← 色の並びがよく似ている。並べて確かめる" if near[0][0] < NEAR else ""
            print(f"{name} に近い競合: " + " / ".join(f"{t} {v:.0f}" for v, t in near) + warn)
    label = font("gothic", "medium", 22)
    block, width = 250, 1500
    row = 210
    sheet = Image.new("RGB", (width, len(icons) * (block + row if rivals else block) + 20), "white")
    draw = ImageDraw.Draw(sheet)
    y = 10
    for name, im in icons:
        draw.text((16, y), name, font=label, fill="#333333")
        x = 16
        for back, gray in (("white", False), ("#1C1C1E", False), ("white", True)):
            draw.rectangle((x - 6, y + 36, x + 470, y + 236), fill=back)
            for s in sizes:
                v = framed(im, s)
                if gray:
                    alpha = v.getchannel("A")
                    v = v.convert("L").convert("RGBA")
                    v.putalpha(alpha)
                sheet.paste(v, (x + 4, y + 46), v)
                x += s + 16
            x += 26
        y += block
        if rivals:
            draw.text((16, y), f"「{a.search}」の上位に混ぜた並び（3番目が自分）", font=label, fill="#333333")
            line = [i for _, i in rivals]
            line.insert(min(2, len(line)), im)
            for k, i in enumerate(line[:12]):
                v = framed(i, 108)
                sheet.paste(v, (16 + k * 123, y + 44), v)
            y += row
    sheet.save(a.out)
    if rivals:
        count = {}
        for _, i in rivals:
            h = hue_name(edge_color(i))
            count[h] = count.get(h, 0) + 1
        print("競合の背景: " + " / ".join(f"{k} {v}本" for k, v in sorted(count.items(), key=lambda t: -t[1])))
    print(f"保存: {a.out}")


if __name__ == "__main__":
    main()
