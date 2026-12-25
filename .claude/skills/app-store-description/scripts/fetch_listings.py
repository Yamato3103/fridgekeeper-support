#!/usr/bin/env python3
"""App Storeの掲載文を評価件数順に表示する（標準ライブラリのみ）。

python3 fetch_listings.py search "賞味期限 管理" [--limit 20]
python3 fetch_listings.py chart 6023 [--limit 30] [--kind free|grossing|paid]
python3 fetch_listings.py id 6792308089
共通: --country jp  --chars 600（表示する説明文の字数。0で全文）
"""
import argparse
import html
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15"
API = "https://itunes.apple.com"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            # 短時間に取りすぎると429になる。指定された秒数だけ待ってから再試行する
            if e.code != 429 or attempt == 3:
                raise
            wait = e.headers.get("Retry-After", "")
            time.sleep((int(wait) if wait.isdigit() else 3) + 2 * attempt)


def get_json(url):
    # 検索APIは混むと空やHTMLを返すので、間を空けて再試行する
    for wait in (3, 6, 0):
        try:
            return json.loads(get(url))
        except (json.JSONDecodeError, OSError) as e:
            error = e
            time.sleep(wait)
    raise SystemExit(f"取得できませんでした: {url}\n{error}")


def subtitle(app, country):
    try:
        page = get(f"https://apps.apple.com/{country}/app/id{app['trackId']}")
    except OSError:
        return "（取得失敗）"
    m = re.search(r'</h1>\s*<p class="subtitle[^>]*>(.*?)</p>', page, re.S)
    text = html.unescape(m.group(1)).strip() if m else ""
    # 未設定のときはカテゴリ名が表示される
    return "（未設定）" if not text or text in app.get("genres", []) else text


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=["search", "chart", "id"])
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--kind", choices=["free", "grossing", "paid"], default="free")
    p.add_argument("--country", default="jp")
    p.add_argument("--chars", type=int, default=600)
    a = p.parse_args()

    if a.mode == "search":
        q = urllib.parse.urlencode({"term": a.query, "country": a.country, "entity": "software", "limit": a.limit})
        apps = get_json(f"{API}/search?{q}")["results"]
    else:
        ids = a.query
        if a.mode == "chart":
            feed = get_json(f"{API}/{a.country}/rss/top{a.kind}applications/limit={a.limit}/genre={a.query}/json")
            entries = feed["feed"].get("entry", [])
            entries = entries if isinstance(entries, list) else [entries]
            ids = ",".join(e["id"]["attributes"]["im:id"] for e in entries)
        apps = get_json(f"{API}/lookup?id={ids}&country={a.country}")["results"]

    apps = sorted((x for x in apps if "description" in x), key=lambda x: -x.get("userRatingCount", 0))
    with ThreadPoolExecutor(5) as pool:
        subs = list(pool.map(lambda x: subtitle(x, a.country), apps))
    for app, sub in zip(apps, subs):
        d = app["description"]
        print(f"===== {app['trackName']}（id{app['trackId']}）")
        print(f"サブタイトル: {sub}")
        print(f"評価 {app.get('userRatingCount', 0):,}件 / {app.get('averageUserRating', 0):.1f} / {app.get('formattedPrice', '')} / 説明文{len(d)}字")
        print((d if a.chars == 0 else d[:a.chars]).strip(), "\n")
    print(f"{len(apps)}本")


if __name__ == "__main__":
    main()
