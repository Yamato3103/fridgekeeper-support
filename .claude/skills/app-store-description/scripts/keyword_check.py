#!/usr/bin/env python3
"""検索語ごとに、App Storeの検索結果上位の強さと自分のアプリの順位を調べる（標準ライブラリのみ）。

python3 keyword_check.py "賞味期限" "冷蔵庫 管理" --app 6792308089
  中央値: 上位アプリの評価件数の中央値（小さいほど入りやすい）
  新顔  : 評価10件未満の本数（多いほど入りやすい）
  名前  : 検索語をすべて名前に含む本数
順位はWeb版の検索結果（約12位まで）で、iPhoneでの表示とは異なることがある。
"""
import argparse
import re
import statistics
import urllib.parse

from fetch_listings import API, get, get_json


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("keywords", nargs="+")
    p.add_argument("--app", help="自分のアプリのID")
    p.add_argument("--country", default="jp")
    a = p.parse_args()
    for k in a.keywords:
        page = get(f"https://apps.apple.com/{a.country}/iphone/search?term={urllib.parse.quote(k)}")
        ids = list(dict.fromkeys(re.findall(r'href="[^"]*/app/[^"]*id(\d+)', page)))
        if not ids:
            print(f"{k}: 結果を取得できませんでした")
            continue
        found = {str(x["trackId"]): x for x in get_json(f"{API}/lookup?id={','.join(ids)}&country={a.country}")["results"]}
        apps = [found[i] for i in ids if i in found]
        n = [x.get("userRatingCount", 0) for x in apps]
        named = sum(all(w.lower() in x["trackName"].lower() for w in k.split()) for x in apps)
        rank = ""
        if a.app:
            rank = f" / 自分 {ids.index(a.app) + 1}位" if a.app in ids else " / 自分 圏外"
        print(f"{k}: 中央値{statistics.median(n):,.0f} / 新顔{sum(x < 10 for x in n)} / 名前{named} / {len(ids)}本中{rank}")
        print("   上位3本: " + "、".join(f"{x['trackName']}({x.get('userRatingCount', 0):,})" for x in apps[:3]))


if __name__ == "__main__":
    main()
