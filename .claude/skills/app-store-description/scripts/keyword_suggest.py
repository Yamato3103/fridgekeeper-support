#!/usr/bin/env python3
"""App Storeの検索候補（入力中に出る語）を集める。実際に検索されている言い方が分かる（標準ライブラリのみ）。

python3 keyword_suggest.py 冷蔵庫 賞味期限
python3 keyword_suggest.py 冷蔵庫 --deep            # 出た候補をもう一度入力して広げる
python3 keyword_suggest.py 冷蔵庫 --plain | xargs -d '\\n' python3 keyword_check.py --app <アプリID>
並びはApple側の順で、上ほどよく使われていると考えられるが、検索回数は分からない。
search.itunes.apple.com への接続が必要。非公式の窓口なので、使えなくなることがある。
"""
import argparse
import html
import re
import urllib.parse
import urllib.request

URL = "https://search.itunes.apple.com/WebObjects/MZSearchHints.woa/wa/hints?clientApplication=Software&term="
STORE = {"jp": "143462-9,29", "us": "143441-1,29"}


def suggest(term, country="jp"):
    req = urllib.request.Request(URL + urllib.parse.quote(term), headers={
        "X-Apple-Store-Front": STORE[country], "User-Agent": "iTunes-iPhone/18.0 (iPhone; iOS 18.0)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8", "replace")
    return [html.unescape(x) for x in re.findall(r"<key>term</key>\s*<string>(.*?)</string>", body, re.S)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("terms", nargs="+")
    p.add_argument("--country", default="jp", choices=sorted(STORE))
    p.add_argument("--deep", action="store_true")
    p.add_argument("--plain", action="store_true", help="語だけを1行ずつ出す")
    a = p.parse_args()
    seen = set()
    for t in a.terms:
        first = suggest(t, a.country)
        rows = [(t, first)]
        if a.deep:
            rows += [(x, suggest(x, a.country)) for x in first if x != t]
        for q, words in rows:
            new = [w for w in words if w not in seen]
            seen.update(new)
            if a.plain:
                print(*new, sep="\n")
            elif new or q == t:
                print(f"{q}: " + (" / ".join(new) or "候補なし"))


if __name__ == "__main__":
    main()
