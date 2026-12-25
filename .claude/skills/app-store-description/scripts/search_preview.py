#!/usr/bin/env python3
"""検索結果で、競合と並んだときの見え方を画像にする（Pillowが必要: pip install pillow）。

python3 search_preview.py design.json --shots 出力先 --search "冷蔵庫管理アプリ" --out 検索結果.png
design.json の name / subtitle / icon / app_id と、make_screenshots.py の出力（01〜03.png）を使う。
配置は検索結果に似せた目安で、実際の画面や表示順とは異なる。自分のアプリは2番目に置く。
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

from design_common import clip, download, font, load_design, open_image, rounded, search_apps
from fetch_listings import subtitle

W, PAD, S = 780, 32, 2  # 幅390ptの画面を2倍で描く
SHOT = ((W - 2 * PAD - 2 * 12) // 3, 500)


def card(app, dark):
    ink, sub, back = ("white", "#98989F", "#000000") if dark else ("black", "#8A8A8E", "white")
    im = Image.new("RGB", (W, 128 + 60 + SHOT[1] + 60), back)
    d = ImageDraw.Draw(im)
    icon = rounded(app["icon"].resize((128, 128), Image.LANCZOS), 29)
    im.paste(icon, (PAD, 20), icon)
    x, room = PAD + 128 + 24, W - PAD - 150 - (PAD + 128 + 24) - 16
    f, g = font("gothic", "medium", 16 * S), font("gothic", "medium", 13 * S)
    d.text((x, 34), clip(d, app["name"], f, room), font=f, fill=ink)
    d.text((x, 82), clip(d, app["subtitle"], g, room), font=g, fill=sub)
    d.rounded_rectangle((W - PAD - 140, 54, W - PAD, 112), 29, fill="#2C2C2E" if dark else "#EEEEF0")
    d.text((W - PAD - 70, 83), "入手", font=font("gothic", "bold", 15 * S), fill="#0A84FF", anchor="mm")
    count = app["count"]
    d.text((PAD, 160), f"評価 {app['rating']:.1f}（{count:,}件）" if count else "評価なし", font=font("gothic", "medium", 11 * S), fill=sub)
    for k, s in enumerate(app["shots"][:3]):
        if s:
            s = s.copy()
            s.thumbnail(SHOT, Image.LANCZOS)
            s = rounded(s, 18)
            im.paste(s, (PAD + k * (SHOT[0] + 12), 204), s)
    return im


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("design")
    p.add_argument("--shots", required=True, help="make_screenshots.py の出力先")
    p.add_argument("--search", required=True)
    p.add_argument("--limit", type=int, default=5, help="並べる競合の数")
    p.add_argument("--dark", action="store_true")
    p.add_argument("--country", default="jp")
    p.add_argument("--out", default="search_preview.png")
    a = p.parse_args()
    design, base = load_design(a.design)
    if missing := [k for k in ("name", "subtitle", "icon") if not design.get(k)]:
        raise SystemExit(f"設定ファイルに {'、'.join(missing)} がありません")
    files = [Path(a.shots) / f"{n:02}.png" for n in (1, 2, 3)]
    mine = {"name": design["name"], "subtitle": design["subtitle"], "icon": open_image(base / design["icon"]).convert("RGB"),
            "rating": design.get("rating", 0), "count": design.get("rating_count", 0),
            "shots": [open_image(f).convert("RGB") for f in files if f.exists()]}
    apps = search_apps(a.search, a.limit, a.country, design.get("app_id"))

    def rival(x):
        sub = subtitle(x, a.country)
        return {"name": x["trackName"], "subtitle": x["primaryGenreName"] if sub.startswith("（") else sub,
                "icon": download(x["artworkUrl512"], "256x256") or Image.new("RGB", (256, 256), "#CCCCCC"),
                "rating": x.get("averageUserRating", 0), "count": x.get("userRatingCount", 0),
                "shots": [download(u, "600x1000") for u in x.get("screenshotUrls", [])[:3]]}
    with ThreadPoolExecutor(4) as pool:
        cards = [card(x, a.dark) for x in pool.map(rival, apps)]
    cards.insert(min(1, len(cards)), card(mine, a.dark))
    cols = min(3, len(cards))
    rows = -(-len(cards) // cols)
    sheet = Image.new("RGB", (cols * W, rows * cards[0].height), "black" if a.dark else "white")
    for k, c in enumerate(cards):
        sheet.paste(c, (k % cols * W, k // cols * c.height))
    sheet.save(a.out)
    print(f"「{a.search}」: " + " / ".join(x["trackName"][:14] for x in apps))
    print(f"保存: {a.out}（左上から2番目が自分）")


if __name__ == "__main__":
    main()
