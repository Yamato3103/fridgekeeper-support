---
name: ios-app-ops
description: Use when planning, submitting, monetizing or running an iPhone app as an individual developer — 審査, リジェクト, 却下, 提出前チェック, 提出期限, 年齢区分, プライバシーポリシー, プライバシー表示, 個人情報, 特商法, 商標, 手数料, Small Business Program, 課金, サブスク, 買い切り, 広告, AdMob, 税, 継続率, 通知, アラーム, 評価のお願い, レビュー依頼のタイミングと頻度, requestReview, レビュー返信, TestFlight, 段階公開, クラッシュ, 起動時間, データ移行, バックアップ, アップデート計画. 冷蔵庫キーパー、カイモノート、オニリマ、スポットキーパー、One Step、次これ（Next Step）は依頼者が公開中のiPhoneアプリで、点検済みの記録がこの中にある。掲載文・スクリーンショット・アイコンは app-store-description、画面設計は ios-app-ui を使う.
---

# iPhoneアプリの開発・公開・運用（個人開発向け）

審査、お金、日本の法律、使い続けてもらう工夫、品質をまとめたもの。根拠はAppleと官公庁の原文を優先した。

**規則・料率・期限は変わる。** ここの記述は2026年12月27日に確認したもの。提出・契約・申告の前に、必ずリンク先の最新版を開く。法律と税は一般情報で、個別の判断は専門家か役所の窓口に確かめる。

## どれを読むか

| やりたいこと | 読むもの |
|---|---|
| 期限を確かめる、提出前に点検する | [references/calendar.md](references/calendar.md) |
| 審査に通す、却下に対応する | [references/review.md](references/review.md) |
| 課金・広告・手数料・税を決める | [references/money.md](references/money.md) |
| プライバシー、特商法、商標を確かめる | [references/japan-law.md](references/japan-law.md) |
| 通知、継続、口コミへの返信を決める | [references/growth.md](references/growth.md) |
| レビュー（評価）をいつ・何回お願いするか決める | [references/review-prompt.md](references/review-prompt.md) |
| 消えない・落ちない・遅くないを確かめる | [references/quality.md](references/quality.md) |
| 公開中の6本で次にやること | [examples/six-apps-actions.md](examples/six-apps-actions.md) |
| 出典と、確認できていないこと | [references/sources.md](references/sources.md) |

## 迷ったときの順番

①法律・審査・期限 → ②データが消えないこと、正しく鳴ること → ③一番多い用事が済むこと → ④続けて使ってもらうこと → ⑤お金。⑤のために①〜④を崩さない。

## 手順

1. **作る前。** 同じ用途の人気アプリと何が違うかを1文で書く。書けなければ作り始めない（審査指針4.3(b)と、公開後に選ばれるかの両方に関わる）。名前は商標とストアの両方で検索する。
2. **作る。** 集めるデータを先に決め、要らないものは集めない。保存の形には最初から版番号を付ける。外部の部品（SDK）を1つ足すたびに、何を送るかを調べて控える。
3. **出す前。** [提出前の点検表](references/calendar.md#提出前の点検表)を、開発中のビルドでなくTestFlight版で通す。
4. **出した直後の7日間。** 通常の更新は段階公開にし、クラッシュと口コミを毎日見る。悪ければ止めて直す（止めても、自分で更新する人には届く）。急ぐ修正は全員に出す。
5. **毎月。** App Store Connectで、表示→ダウンロード→継続→売上のどこで減っているかを1か所だけ選んで直す。一度に複数変えると、何が効いたか分からない。

## 答えるときの決まり

- 期限や金額を言うときは、日付と出典を付ける。今日より前の期限は「過ぎている」と伝える。
- 「公式」「公的機関」「研究」「業界調査」「個人の報告」を分けて書く。調査の相関を「こうすれば上がる」と言い換えない。
- コードや設定を見ていないことは「未確認」と書き、確かめ方を添える。
- 鍵、パスワード、住所、本名を、公開リポジトリや会話に書かせない。
- 評価の購入、見返り付きの評価依頼、審査に機能を隠すことは提案しない。
