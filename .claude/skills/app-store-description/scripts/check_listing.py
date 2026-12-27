#!/usr/bin/env python3
"""ストア掲載文の検査。Markdownの「## 欄名」ごとに字数と表現を調べる。

使い方: python3 check_listing.py 原稿.md           # 完成原稿。必要な欄の抜けも調べる
        python3 check_listing.py 原稿.md --partial # 一部の欄だけを直したとき
欄名: アプリ名 / サブタイトル / キーワード / プロモーションテキスト / 説明文
      タイトル(Google Play) / 簡単な説明(Google Play) / 詳しい説明(Google Play)
「## スクリーンショット」の表（| 枚 | 見出し | 補足 | 撮る画面 |）があれば、それも調べる。
Google Play用は「## スクリーンショット（Google Play）」。
エラー=提出要件や記載の抜け、警告=確認が必要なことと編集の目安。エラーがあれば終了コード1。
存在しない機能や、料金の間違いは検出できない。必ず目で照合する。
"""
import re
import sys

LIMITS = {
    "アプリ名": 30, "サブタイトル": 30, "キーワード": 100,
    "プロモーションテキスト": 170, "説明文": 4000,
    "タイトル(Google Play)": 30, "簡単な説明(Google Play)": 80,
    "詳しい説明(Google Play)": 4000,
}
# 欄名の書き間違いとして知らせるもの
SIMILAR = {"名前": "アプリ名", "タイトル": "タイトル(Google Play)", "紹介文": "説明文", "説明": "説明文", "詳しい説明": "詳しい説明(Google Play)",
           "簡単な説明": "簡単な説明(Google Play)", "プロモーション文": "プロモーションテキスト", "プロモーション": "プロモーションテキスト",
           "スクショ": "スクリーンショット"}
REQUIRED = [("アプリ名", "サブタイトル", "キーワード", "説明文"),
            ("タイトル(Google Play)", "簡単な説明(Google Play)", "詳しい説明(Google Play)")]
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u2604\u2614\u2615\u2705\u274C\u2728\u2B50\uFE0F]")
OTHER_OS = re.compile(r"android|アンドロイド|google\s*play", re.I)
PRICE = re.compile(r"[¥￥]\s*\d|\d+\s*円|無料|セール|割引")
RANK = re.compile(r"No\.?\s?1|#1|ナンバーワン|[第]?1位|日本一|世界一|最高の|最強", re.I)


def heads(text):
    return [h.strip().replace("（", "(").replace("）", ")") for h in re.findall(r"(?m)^## +(.+)$", text)]


def check_structure(text, fields, partial):
    """見出しの重複・書き間違い・欄の抜け"""
    errors, names = [], heads(text)
    for n in dict.fromkeys(names):
        if names.count(n) > 1 and (n in LIMITS or n.startswith("スクリーンショット")):
            errors.append(f"{n}: 見出しが{names.count(n)}回あります。1つにまとめてください")
        if n in SIMILAR and SIMILAR[n] not in fields:
            errors.append(f"見出し「{n}」は検査されません。「{SIMILAR[n]}」にしてください")
    if not partial:
        for group in REQUIRED:
            if any(k in fields for k in group):
                errors += [f"{k}: 欄がありません（一部だけの検査なら --partial）" for k in group if k not in fields]
    return errors


def parse(text):
    fields = {}
    for part in re.split(r"(?m)^## +", text)[1:]:
        head, _, body = part.partition("\n")
        name = head.strip().replace("（", "(").replace("）", ")")
        if name in LIMITS:
            fence = re.search(r"```[^\n]*\n(.*?)\n```", body, re.S)
            fields[name] = (fence.group(1) if fence else body).strip()
    return fields


def parse_shots(text, play=False):
    """スクリーンショット案の表を [(見出しの行のリスト, 補足, 撮る画面)] にする。表がなければNone"""
    suffix = r"[ \t]*[（(]Google Play[）)]" if play else ""
    m = re.search(rf"(?ms)^## +スクリーンショット{suffix}[ \t]*$(.*?)(?=^## |\Z)", text)
    if not m:
        return None
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].isdigit():
            rows.append(([x.strip() for x in re.split("[/／]", cells[1]) if x.strip()], cells[2], cells[3] if len(cells) > 3 else ""))
    return rows


def check_shots(shots, play=False):
    errors, warns, title = [], [], "スクリーンショット(Google Play)" if play else "スクリーンショット"
    limit = 8 if play else 10
    if len(shots) > limit:
        errors.append(f"{title}: {len(shots)}枚。上限は{limit}枚です")
    elif play and len(shots) < 2:
        errors.append(f"{title}: {len(shots)}枚。2枚以上必要です")
    elif len(shots) < (4 if play else 5):
        warns.append(f"{title}: {len(shots)}枚。{4 if play else 5}枚以上が目安です")
    for n, (head, sub, screen) in enumerate(shots, 1):
        label, everything = f"{title}{n}枚目", "".join(head) + sub
        if not screen:
            errors.append(f"{label}: 「撮る画面」がありません")
        if not head and not play:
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
        if not play and OTHER_OS.search(everything):
            errors.append(f"{label}: 他のOS・ストアへの言及を外してください")
        if RANK.search(everything):
            (errors if play else warns).append(f"{label}: 「{RANK.search(everything).group()}」" + ("は使えません" if play else "には調査元・時期・対象の注記が必要です"))
        if not play and n == 1 and "アプリ" not in everything:
            warns.append(f"{label}: 何のアプリか（〜アプリ）が書かれていません")
    return errors, warns


def check(fields, notes):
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
        if play and RANK.search(text):
            errors.append(f"{name}: 順位の表現「{RANK.search(text).group()}」は使えません")
        elif RANK.search(text):
            warns.append(f"{name}: 「{RANK.search(text).group()}」には調査元・時期・対象の注記が必要です")
        if play and EMOJI.search(text):
            (errors if name == "タイトル(Google Play)" else warns).append(f"{name}: 絵文字「{EMOJI.search(text).group()}」を外してください")
        promo = r"割引|セール|\d+\s*[%％]\s*(オフ|OFF)|期間限定|受賞" + ("" if desc else r"|\d+\s*円|[¥￥]\s*\d|ダウンロード(突破|達成)|人気|広告(なし|ゼロ)")
        if play and (m := re.search(promo, text, re.I)):
            errors.append(f"{name}: 宣伝の語「{m.group()}」は規約違反になることがあります")
        half = {"タイトル(Google Play)": 15, "簡単な説明(Google Play)": 40}.get(name)
        if half and LIMITS[name] >= len(text) > half:
            notes.append(f"{name}: {len(text)}字。公式ページに全角{half}字という記載もあるため、入力欄に入るか確認してください")
        if re.search("絶対に|必ず|確実に|完全に|必要(が|は)?なくなる|いらなくなる", text):
            warns.append(f"{name}: 「{re.search('絶対に|必ず|確実に|完全に|必要(が|は)?なくなる|いらなくなる', text).group()}」は結果の保証に読めます。機能の事実に置き換えられないか確認してください")
        if not play:
            if EMOJI.search(text):
                errors.append(f"{name}: 絵文字「{EMOJI.search(text).group()}」を外してください")
            if OTHER_OS.search(text):
                errors.append(f"{name}: 他のOS・ストアへの言及「{OTHER_OS.search(text).group()}」を外してください")
        if name == "サブタイトル" and len(text) < 15:
            warns.append(f"{name}: {len(text)}字。枠が余っています")
        if re.search(r"(満足度|リピート率|継続率|推奨)[^。\n]{0,8}\d+(\.\d+)?\s*[%％]", text):
            warns.append(f"{name}: 満足度などの割合は、調査の対象・方法・時期を示せるときだけ使えます")
        if desc:
            long = [s.strip() for s in re.split(r"[。！？!?\n]", text) if len(s.strip()) > 60 and "http" not in s]
            if long:
                warns.append(f"{name}: 60字を超える文が{len(long)}つあります（「{long[0][:20]}…」）。論点が1つか確認してください")
            if not play and re.search(r"[¥￥]\s*\d|\d\s*円", text):
                warns.append(f"{name}: 具体的な金額があります。Appleは説明文に価格を書かないよう勧めています")
            top = [x.strip() for x in text.splitlines() if x.strip()][:3]
            if "アプリ" not in "".join(top):
                warns.append(f"{name}: 最初の3行に「◯◯アプリ」がなく、何のアプリか伝わりにくいです")
            if not play and len(top[0]) > 40:
                warns.append(f"{name}: 1行目が{len(top[0])}字。40字以内が目安です")
            if m := re.search("忘れ|面倒|めんどう|悩|困|無駄|ムダ|うっかり|不安", top[0]):
                warns.append(f"{name}: 1行目に困りごとの語「{m.group()}」があります。できることから始められないか検討してください")
            if not play and len("".join(top)) > 120:
                warns.append(f"{name}: 最初の3行が{len(''.join(top))}字。120字以内が目安です")
            if not play and re.search("広告(なし|は?ありません)|(登録|アカウント)[^。]{0,4}(不要|なし)|買い切り", "".join(top)):
                warns.append(f"{name}: 冒頭で条件面（広告・登録・料金）を売りにしています。使い勝手を先に書けないか検討してください")
            if re.search("課金|有料|プレミアム", text) and not re.search("買い切り|月額|年額|サブスク|自動更新|一度購入", text):
                warns.append(f"{name}: 課金があるのに、買い切りか月額かが書かれていません")
    if "キーワード" in fields:
        raw = fields["キーワード"]
        if re.search(r",\s|\s,|、", raw):
            errors.append("キーワード: 半角カンマだけで区切り、カンマの前後に空白を入れないでください")
        if len(raw) <= 100 < (size := len(raw.encode())):
            fit = raw.encode()[:101].decode(errors="ignore").rpartition(",")[0]
            notes.append(f"キーワード: {len(raw)}字・{size}バイト。公式の説明が100字と100バイトで食い違うため、入力欄に最後まで入るか確認してください。100バイトに収まるのは「{fit}」まで")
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
    args = [a for a in sys.argv[1:] if a != "--partial"]
    if len(args) != 1:
        sys.exit(__doc__)
    with open(args[0], encoding="utf-8") as f:
        text = f.read()
    fields, tables = parse(text), {p: parse_shots(text, p) for p in (False, True)}
    if [] in tables.values():
        sys.exit("スクリーンショットの節に「| 1 | 見出し | 補足 | 撮る画面 |」の形の行がありません")
    errors, warns, notes = check_structure(text, fields, "--partial" in sys.argv), [], []
    if not fields and not any(tables.values()) and not errors:
        sys.exit("検査できる欄がありません。「## 説明文」のような見出しを付けてください")
    for name, body in fields.items():
        print(f"{name}: {len(body)}/{LIMITS[name]}字")
    e, w = check(fields, notes)
    errors, warns = errors + e, warns + w
    for play, shots in tables.items():
        if shots:
            print(f"スクリーンショット{'(Google Play)' if play else ''}: {len(shots)}枚")
            e, w = check_shots(shots, play)
            errors, warns = errors + e, warns + w
    for label, items in (("エラー", errors), ("警告", warns), ("確認", notes)):
        for x in items:
            print(f"{label}: {x}")
    print(f"エラー{len(errors)}件 / 警告{len(warns)}件 / 入力時の確認{len(notes)}件")
    print("機能・料金・許可が事実どおりかは検査していません。目で照合してください。")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
