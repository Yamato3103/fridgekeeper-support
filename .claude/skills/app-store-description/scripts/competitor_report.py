#!/usr/bin/env python3
"""競合アプリの強みと弱みを1本ずつまとめる（標準ライブラリのみ）。

python3 competitor_report.py search "賞味期限管理アプリ" --limit 8
python3 competitor_report.py id 1027284532,6786486488 --reviews 8
出るもの: 名前、サブタイトル、評価、カテゴリ、課金額、直近1年の更新回数、星3以下のレビュー
レビューは製品ページと配信（最新50件）で見られる分だけで、全件ではない。
"""
import argparse
import datetime
import json
import re
import urllib.parse

from fetch_listings import API, get, get_json


def walk(x):
    if isinstance(x, dict):
        yield x
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


def page_data(app_id, country):
    """製品ページに埋め込まれたデータから、サブタイトル・課金額・更新日・レビューを取り出す"""
    try:
        page = get(f"https://apps.apple.com/{country}/app/id{app_id}")
    except OSError:
        return None
    blocks = [b for b in re.findall(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', page, re.S) if "shelfMapping" in b]
    if not blocks:
        return None
    data = json.loads(blocks[0])["data"][0]["data"]
    shelves = data["shelfMapping"]
    prices = re.findall(r'"leadingText": "([^"]*)"[^{}]*?"trailingText": "([^"]*\d[^"]*)"',
                        json.dumps(shelves.get("information"), ensure_ascii=False))
    dates, reviews = set(), {}
    for x in walk(shelves.get("mostRecentVersion")):
        if x.get("$kind") == "TitledParagraph" and x.get("secondarySubtitle"):
            try:
                dates.add((datetime.datetime.strptime(x["secondarySubtitle"][4:15], "%b %d %Y").date(), x.get("primarySubtitle")))
            except ValueError:
                pass
    for x in walk(shelves.get("allProductReviews")):
        if "contents" in x and "rating" in x:
            reviews[x["contents"]] = x["rating"]
    return {"subtitle": (data.get("lockup") or {}).get("subtitle") or "", "prices": prices, "dates": dates, "reviews": reviews}


def feed_reviews(app_id, country):
    try:
        entries = json.loads(get(f"{API}/{country}/rss/customerreviews/page=1/id={app_id}/sortby=mostrecent/json"))["feed"].get("entry", [])
    except (OSError, json.JSONDecodeError, KeyError):
        return {}
    entries = [entries] if isinstance(entries, dict) else entries
    return {e["content"]["label"]: int(e["im:rating"]["label"]) for e in entries if "im:rating" in e}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=["search", "id"])
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=8)
    p.add_argument("--reviews", type=int, default=5, help="表示する星3以下のレビュー数")
    p.add_argument("--country", default="jp")
    a = p.parse_args()
    if a.mode == "id":
        ids = a.query.split(",")
    else:
        page = get(f"https://apps.apple.com/{a.country}/iphone/search?term={urllib.parse.quote(a.query)}")
        ids = list(dict.fromkeys(re.findall(r'href="[^"]*/app/[^"]*id(\d+)', page)))[:a.limit]
    if not ids:
        raise SystemExit("アプリが見つかりませんでした")
    info = {str(x["trackId"]): x for x in get_json(f"{API}/lookup?id={','.join(ids)}&country={a.country}")["results"]}
    year_ago = datetime.date.today() - datetime.timedelta(days=365)
    for i in ids:
        x = info.get(i)
        if not x:
            continue
        d = page_data(i, a.country)
        print(f"\n■ {x['trackName']}（{i}）")
        print(f"  評価 {x.get('averageUserRating', 0):.1f} / {x.get('userRatingCount', 0):,}件  カテゴリ {x['primaryGenreName']}  公開 {x['releaseDate'][:7]}")
        if not d:
            print("  製品ページを読めませんでした（サブタイトル・課金・更新・レビューは不明）")
            continue
        # 未設定のときはカテゴリ名が入っている
        sub = "" if d["subtitle"] in x.get("genres", []) else d["subtitle"]
        print(f"  サブタイトル: {sub or 'なし'}")
        print("  課金: " + (" / ".join(f"{n} {v}" for n, v in d["prices"][:6]) or "なし"))
        recent = sum(day >= year_ago for day, _ in d["dates"])
        print(f"  直近1年の更新: {recent}回" + ("以上" if d["dates"] and min(d["dates"])[0] >= year_ago and len(d["dates"]) >= 20 else ""))
        low = [(s, t) for t, s in {**feed_reviews(i, a.country), **d["reviews"]}.items() if s <= 3]
        for s, t in low[:a.reviews]:
            print(f"  ★{s} " + re.sub(r"\s+", " ", t)[:140])


if __name__ == "__main__":
    main()
