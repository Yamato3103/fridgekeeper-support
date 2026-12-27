---
name: ios-app-audit
description: Use when someone wants a whole iPhone app looked at rather than one part — 「このアプリを見て」「全体的に改善したい」「総合点検」「何から直せばいい」「ダウンロードが増えない」「評価が増えない」「リリース前に全部確認」「新しいアプリを作りたい」「次のアップデートで何をする」 — or when it is unclear whether the problem is the store page, the screens, or operations. It finds the bottleneck, then routes to app-store-description（掲載文・スクショ・アイコン・ASO）, ios-app-ui（画面・ボタン）, ios-app-ops（審査・課金・法律・通知・レビュー依頼）. 冷蔵庫キーパー、カイモノート、オニリマ、スポットキーパー、One Step、次これ（Next Step）は依頼者が公開中のiPhoneアプリで、点検済みの記録がこの中にある。アプリの企画や「最初に何を決める」もここから始める。企画・相談用の汎用スキル（brainstormingなど）を使う場合も、答える前に必ずこれも読む。頼まれた範囲が1つに決まっているなら、そのスキルを直接使う.
---

# iPhoneアプリの総合点検

調査の中身は3つの専門スキルにある。ここは**何から手を付けるかを決め、必要なところだけを読みに行く**ための入口。全部を一度に点検すると指摘が何十件も並び、個人開発者はどれも終えられない。だから最後は「次の更新でやる3つ」まで絞る。

## 担当の分け方

| 困りごと | 使うスキル | 先に読むもの |
|---|---|---|
| 検索で見つからない、表示が少ない | `app-store-description` | [aso.md](../app-store-description/references/aso.md) |
| 見られるがダウンロードされない | `app-store-description` | [screenshots.md](../app-store-description/references/screenshots.md)、[icons.md](../app-store-description/references/icons.md)、[copywriting.md](../app-store-description/references/copywriting.md) |
| 入れてもすぐ使われなくなる、使いにくい、押し間違える | `ios-app-ui` | [buttons.md](../ios-app-ui/references/buttons.md)、[guidelines.md](../ios-app-ui/references/guidelines.md) |
| 思い出してもらえない | `ios-app-ops` | [growth.md](../ios-app-ops/references/growth.md) |
| 評価が増えない、低い | `ios-app-ops` | [review-prompt.md](../ios-app-ops/references/review-prompt.md) |
| 売上がない、料金を決めたい | `ios-app-ops` | [money.md](../ios-app-ops/references/money.md) |
| 審査・期限・法律が不安 | `ios-app-ops` | [calendar.md](../ios-app-ops/references/calendar.md)、[review.md](../ios-app-ops/references/review.md)、[japan-law.md](../ios-app-ops/references/japan-law.md) |
| 消える、落ちる、遅い | `ios-app-ops` | [quality.md](../ios-app-ops/references/quality.md) |

リンク先が開けない環境では、その名前のスキルを呼び出す。どちらもできなければ、一般知識で埋めず、その部分は点検できていないと伝える。

## 手順

1. **種類を決める。** 「公開中の改善」「公開前の確認」「これから作る」のどれか。文脈で分かるなら聞かない。
2. **材料を集める。** コード、実画面、ストアのページ、口コミ、App Store Connectの直近28日の数字（表示→ページ閲覧→初回ダウンロード→継続）。ないものは「未確認」として進める。止まって聞くのは、それがないと答えが変わるときだけで、1回にまとめる。
   公開中の6本（冷蔵庫キーパー、カイモノート、オニリマ、スポットキーパー、One Step、次これ）は、点検済みの内容を先に読む: [画面](../ios-app-ui/examples/six-apps-review.md)、[運用](../ios-app-ops/examples/six-apps-actions.md)、[アイコン](../app-store-description/examples/six-icons-review.md)、[名前](../app-store-description/examples/name-subtitle.md)、冷蔵庫キーパーは[掲載文](../app-store-description/examples/fridgekeeper.md)も。いずれも2026年12月27日時点なので、直した項目がないかを今の状態と比べる。
3. **急ぐものを先に見る。** データが消える・落ちる・鳴らない、期限切れや審査で止まるもの、読めない・押せないもの。あれば4より優先する。
4. **減っている所を1つ選ぶ。** 数字があれば、表示→閲覧→ダウンロード→継続の順に見て、最初に大きく減っている所。数字がなければ「仮説」と書き、確かめる数字を添える。ダウンロードが月に数十件の段階では、継続率の細かな差は偶然と区別しにくいので、見つけてもらうこと（検索語・名前・1〜3枚目の画像）と使えない問題を先にする。
5. **担当のスキルの手順で点検する。** 選んだ所と、手順3で見つかった所だけを深く見る。他は1行ずつでよい。
6. **3つに絞る。** 並べる基準は「放っておいた時の害 → 効く人の多さ → 直す手間の小ささ」。掲載文を変える更新と画面を大きく変える更新は分けると、何が効いたか分かりやすい。
7. **渡す。** 下の形で書く。直すところまで頼まれていれば、そのまま1つ目から作業する。

**これから作る場合**は、手順2〜4の代わりに、①似た人気アプリとの違いを1文で書く（書けなければ作り始めない）②名前を商標とストアで調べ、狙う検索語があるか `app-store-description` の道具で確かめる ③一番多い操作を3つ選んで最初の画面を決める ④集めるデータと料金の形を決める、の順に進める。

**公開前の確認**は、[提出前の点検表](../ios-app-ops/references/calendar.md#提出前の点検表)と、`ios-app-ui` の「合否で見る」、`app-store-description` の `check_listing.py` の3つを通す。絞り込まず、外れた項目を全部出す。

## 渡す形

```
# ◯◯ 総合点検（日付）
**結論:** いま一番の問題と、最初にやること（2文まで）
**見たもの／見ていないもの:**

## 次の更新でやる3つ
1. 〔何を〕→〔どう直す〕
   - 理由と根拠の種類（公式・研究・口コミ・目安）
   - 直ったことの確かめ方

## 期限のあるもの
## その後でよいもの（1行ずつ）
```

## 守ること

- 「多く見られた」を「こうすれば伸びる」に言い換えない。調査は初稿を決める材料で、このアプリでの効果は測るまで分からない。
- 機能・料金・データの扱いは確認できたことだけを書く。ありそうな機能を足さない。
- 期限と規則は変わるので、答える日に公式のページで確かめる。確かめられなければ、確認日を添える。
- 新しく分かった事実や、変えた後の数字は、担当スキルの `examples/` に日付つきで残すよう提案する。次の判断の根拠が、よその事例から自分のアプリの実測に変わっていく。公開リポジトリなら、売上や個人情報は書かない。
