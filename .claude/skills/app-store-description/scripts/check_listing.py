#!/usr/bin/env python3
"""ストア掲載文の検査。Markdownの「## 欄名」ごとに字数と表現を調べる。

使い方: python3 check_listing.py 原稿.md
欄名: アプリ名 / サブタイトル / キーワード / プロモーションテキスト / 説明文
      タイトル(Google Play) / 簡単な説明(Google Play) / 詳しい説明(Google Play)
「## スクリーンショット」の表（| 枚 | 見出し | 補足 | 撮る画面 |）があれば、それも調べる。
上記以外の見出しは無視する。エラーがあれば終了コード1。
"""
import re
import sys

LIMITS = {
    "アプリ名": 30, "サブタイトル": 30, "キーワード": 100,
    "プロモーションテキスト": 170, "説明文": 4000,
    "タイトル(Google Play)": 30, "簡単な説明(Google Play)": 80,
    "詳しい説明(Google Play)": 4000,
}
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u2604\u2614\u2615\u2705\u274C\u2728\u2B50\uFE0F]")
OTHER_OS = re.compile(r"android|アンドロイド|google\s*play", re.I)
PRICE = re.compile(r"[¥￥]\s*\d|\d+\s*円|無料|セール|割引")
RANK = re.compile(r"No\.?\s?1|#1|ナンバーワン|[第]?1位|日本一|世界一|最高の|最強", re.I)


def parse(text):
    fields = {}
    for part in re.split(r"(?m)^## +", text)[1:]:
        head, _, body = part.partition("\n")
        name = head.strip().replace("（", "(").replace("）", ")")
        if name in LIMITS:
            fence = re.search(r"```[^\n]*\n(.*?)\n```", body, re.S)
            fields[name] = (fence.group(1) if fence else body).strip()
    return fields


def parse_shots(text):
    """スクリーンショット案の表を [(見出しの行のリスト, 補足)] にする。表がなければNone"""
    m = re.search(r"(?ms)^## +スクリーンショット[ \t]*$(.*?)(?=^## |\Z)", text)
    if not m:
        return None
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].isdigit():
            rows.append(([x.strip() for x in re.split("[/／]", cells[1]) if x.strip()], cells[2]))
    return rows


def check_shots(shots):
    errors, warns = [], []
    if len(shots) > 10:
        errors.append(f"スクリーンショット: {len(shots)}枚。上限は10枚です")
    elif len(shots) < 5:
        warns.append(f"スクリーンショット: {len(shots)}枚。5枚以上が目安です")
    for n, (head, sub) in enumerate(shots, 1):
        label, everything = f"スクリーンショット{n}枚目", "".join(head) + sub
        if not head:
            warns.append(f"{label}: 見出しがありません")
        if len(head) > 2 or len("".join(head)) > 18:
            warns.append(f"{label}: 見出しは2行・18字以内が目安です")
        for x in head:
            if len(x) > 11:
                warns.append(f"{label}: 「{x}」は{len(x)}字。1行9字前後にすると文字を大きくできます")
        if len(sub) > 24:
            warns.append(f"{label}: 補足が{len(sub)}字。1行（24字以内）が目安です")
        if PRICE.search(everything):
            errors.append(f"{label}: 価格・宣伝の語「{PRICE.search(everything).group()}」は審査で止まることがあります")
        if OTHER_OS.search(everything):
            errors.append(f"{label}: 他のOS・ストアへの言及を外してください")
        if RANK.search(everything):
            warns.append(f"{label}: 「{RANK.search(everything).group()}」には調査元・時期・対象の注記が必要です")
        if n == 1 and "アプリ" not in everything:
            warns.append(f"{label}: 何のアプリか（〜アプリ）が書かれていません")
        if n <= 3 and re.search("通知|お知らせ|リマインド", "".join(head)):
            warns.append(f"{label}: 通知は4枚目以降が目安です")
    return errors, warns


def check(fields):
    errors, warns = [], []
    for name, text in fields.items():
        play, desc = "Google Play" in name, name in ("説明文", "詳しい説明(Google Play)")
        if not text:
            errors.append(f"{name}: 空です")
            continue
        if len(text) > LIMITS[name]:
            errors.append(f"{name}: {len(text)}字。上限{LIMITS[name]}字を超えています")
        if name in ("アプリ名", "サブタイトル", "タイトル(Google Play)") and PRICE.search(text):
            errors.append(f"{name}: 価格・宣伝の語「{PRICE.search(text).group()}」は審査で止まることがあります")
        if name == "タイトル(Google Play)" and (RANK.search(text) or EMOJI.search(text)):
            errors.append(f"{name}: 順位の表現と絵文字は使えません")
        elif RANK.search(text):
            warns.append(f"{name}: 「{RANK.search(text).group()}」には調査元・時期・対象の注記が必要です")
        if not play:
            if EMOJI.search(text):
                errors.append(f"{name}: 絵文字「{EMOJI.search(text).group()}」を外してください")
            if OTHER_OS.search(text):
                errors.append(f"{name}: 他のOS・ストアへの言及「{OTHER_OS.search(text).group()}」を外してください")
        if name == "サブタイトル" and len(text) < 15:
            warns.append(f"{name}: {len(text)}字。枠が余っています")
        if desc:
            top = [x.strip() for x in text.splitlines() if x.strip()][:3]
            if "アプリ" not in "".join(top):
                warns.append(f"{name}: 最初の3行に「◯◯アプリ」がなく、何のアプリか伝わりにくいです")
            if not play and len(top[0]) > 40:
                warns.append(f"{name}: 1行目が{len(top[0])}字。40字以内が目安です")
            if not play and len("".join(top)) > 120:
                warns.append(f"{name}: 最初の3行が{len(''.join(top))}字。120字以内が目安です")
            if not play and re.search("広告(なし|は?ありません)|(登録|アカウント)[^。]{0,4}(不要|なし)|買い切り", "".join(top)):
                warns.append(f"{name}: 冒頭で条件面（広告・登録・料金）を売りにしています。使い勝手を先に書けないか検討してください")
            if re.search("課金|有料|プレミアム", text) and not re.search("買い切り|月額|年額|サブスク|自動更新|一度購入", text):
                warns.append(f"{name}: 課金があるのに、買い切りか月額かが書かれていません")
    if "キーワード" in fields:
        raw = fields["キーワード"]
        if re.search(r",\s|\s,|、", raw):
            errors.append("キーワード: 半角カンマだけで区切り、空白を入れないでください")
        words = [w.strip() for w in re.split("[,、]", raw) if w.strip()]
        used = fields.get("アプリ名", "") + "\n" + fields.get("サブタイトル", "")
        for w in words:
            if w.lower() in used.lower():
                warns.append(f"キーワード: 「{w}」は名前かサブタイトルにあるので不要です")
        for w in sorted({w for w in words if words.count(w) > 1}):
            warns.append(f"キーワード: 「{w}」が重複しています")
    name_, sub_ = fields.get("アプリ名", ""), fields.get("サブタイトル", "")
    for w in dict.fromkeys(re.findall(r"[一-龥]{2,}|[ァ-ヶー]{3,}|[A-Za-z]{3,}", sub_)):
        if w in name_:
            warns.append(f"サブタイトル: 「{w}」は名前にもあります。別の語にすると見つかる組み合わせが増えます")
    if name_ and len(name_) < 20:
        warns.append(f"アプリ名: {len(name_)}字。検索される語を足せます")
    return errors, warns


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        text = f.read()
    fields, shots = parse(text), parse_shots(text)
    if shots == []:
        sys.exit("スクリーンショットの節に「| 1 | 見出し | 補足 | 撮る画面 |」の形の行がありません")
    if not fields and not shots:
        sys.exit("検査できる欄がありません。「## 説明文」のような見出しを付けてください")
    for name, body in fields.items():
        print(f"{name}: {len(body)}/{LIMITS[name]}字")
    errors, warns = check(fields)
    if shots:
        print(f"スクリーンショット: {len(shots)}枚")
        e2, w2 = check_shots(shots)
        errors, warns = errors + e2, warns + w2
    for e in errors:
        print("エラー:", e)
    for w in warns:
        print("警告:", w)
    print(f"エラー{len(errors)}件 / 警告{len(warns)}件")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
