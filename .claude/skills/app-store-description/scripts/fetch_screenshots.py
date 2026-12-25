#!/usr/bin/env python3
"""App Storeのスクリーンショットを1枚の一覧画像にまとめる（Pillowが必要: pip install pillow）。

python3 fetch_screenshots.py search "賞味期限" --limit 6 --out 一覧.png
python3 fetch_screenshots.py id 1460380962,6478291625 --shots 8 --out 一覧.png
1アプリ1行。左上の数字はアプリIDと評価件数。
"""
import argparse
import io
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw

from fetch_listings import API, UA, get_json

W, H, GAP, LABEL = 230, 500, 6, 20


def load(url):
    # 末尾の「320x480bb.jpg」を差し替えると任意の大きさで取得できる
    req = urllib.request.Request(url.rsplit("/", 1)[0] + f"/{W}x{H}bb.jpg", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return Image.open(io.BytesIO(r.read())).convert("RGB")
    except OSError as e:
        print(f"取得失敗: {e}")
        return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=["search", "id"])
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=6)
    p.add_argument("--shots", type=int, default=5)
    p.add_argument("--country", default="jp")
    p.add_argument("--out", default="screenshots.png")
    a = p.parse_args()
    if a.mode == "id":
        apps = get_json(f"{API}/lookup?id={a.query}&country={a.country}")["results"]
    else:
        q = urllib.parse.urlencode({"term": a.query, "country": a.country, "entity": "software", "limit": a.limit})
        apps = get_json(f"{API}/search?{q}")["results"]
    apps = [x for x in apps if x.get("screenshotUrls")]
    if not apps:
        raise SystemExit("スクリーンショットのあるアプリが見つかりませんでした")
    sheet = Image.new("RGB", (a.shots * (W + GAP), len(apps) * (H + LABEL)), "white")
    draw = ImageDraw.Draw(sheet)
    with ThreadPoolExecutor(6) as pool:
        for row, app in enumerate(apps):
            y = row * (H + LABEL)
            draw.text((4, y + 4), f"{app['trackId']}  {app.get('userRatingCount', 0):,}", fill="black")
            print(f"{app['trackId']} {app['trackName']} 評価{app.get('userRatingCount', 0):,}件 {len(app['screenshotUrls'])}枚")
            for i, im in enumerate(pool.map(load, app["screenshotUrls"][:a.shots])):
                if im:
                    im.thumbnail((W, H))
                    sheet.paste(im, (i * (W + GAP), y + LABEL))
    sheet.save(a.out)
    print(f"保存: {a.out}")


if __name__ == "__main__":
    main()
