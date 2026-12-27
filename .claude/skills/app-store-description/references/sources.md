# 情報源と更新の手順（2026年12月27日時点）

## 信頼度

迷ったら上を優先する。下の段の情報だけで掲載文の方針を変えない。

1. **公式** — そのまま従う。
2. **手元の調査** — 傾向として使う（benchmarks.md、aso.md）。
3. **方法と件数を公開している外部の調査・実例** — 条件が自分のアプリに近いかを見て、「1件の報告」と書いて使う。
4. **根拠のない数字やまとめ記事** — 使わない。手元で確かめられる仮説としてだけ扱う。

## 公式

| 知りたいこと | 場所 |
|---|---|
| 検索の仕組み | https://developer.apple.com/app-store/search/ |
| 新機能 | https://developer.apple.com/app-store/whats-new/ |
| お知らせ（指針の変更など） | https://developer.apple.com/news/ |
| 製品ページの書き方 | https://developer.apple.com/app-store/product-page/ |
| 画像・素材の指針 | https://developer.apple.com/app-store/asset-best-practices/ |
| 画像の寸法 | https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/ |
| 審査指針（掲載文は2.3） | https://developer.apple.com/app-store/review/guidelines/ |
| 特集 | https://developer.apple.com/app-store/getting-featured/ |
| ストアごとの対応言語 | https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/ |
| Appleの検索順位の論文 | https://arxiv.org/abs/2602.23234 |
| スクリーンショットの審査の説明 | https://developer.apple.com/help/app-review/guideline-reference/2-3-3-screenshots |
| まねと見なされる例の説明 | https://developer.apple.com/help/app-review/guideline-reference/4-1-prevent-copycat-rejection |
| Google Playの順位の考え方 | https://support.google.com/googleplay/android-developer/answer/9958766?hl=ja |
| Google Playの検索対策 | https://support.google.com/googleplay/android-developer/answer/4448378?hl=ja |
| Google Playの掲載情報の指針 | https://support.google.com/googleplay/android-developer/answer/13393723?hl=ja |
| Google Playの新機能 | https://android-developers.googleblog.com/ と https://google.play/the-latest/ |

## 年間ランキング（日本、2026年）

[Appleの一覧](https://apps.apple.com/jp/iphone/story/id6822888594)（iPhoneの無料・有料、各20本。並び順だけで、件数や選び方の説明はない）。無料の上位はChatGPT、Google Gemini、setlog。

## 検索の実測（方法と集計を公開。1回ごとの生データは見つからず。計測ツールの販売元）

ASO Gauge: [検索が読む欄](https://asogauge.com/app-store-search-fields/)、[名前](https://asogauge.com/app-name-study/)、[評価](https://asogauge.com/app-store-ratings-ranking/)、[俗説の検証](https://asogauge.com/aso-myths/)（いずれも2026年12月、本文を確認）。検索の仕組みは予告なく変わるので、計測日を添えて使う。

## コピーの書き方

公的・公式: [文化庁](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93651301_01.pdf)、[消費者庁の表示の調査一覧](https://www.caa.go.jp/policies/policy/representation/fair_labeling/survey/index.html)、[Apple HIG](https://developer.apple.com/design/human-interface-guidelines/writing)。研究と実例の出どころと限界は copywriting.md の3と4に書いた。

使わなかったもの: シカゴ大の見出しの研究（2021年の草稿。著者が引用しないよう求めている）、販売業者のブログにある「◯%増」（件数や条件が書かれていない）、「見出し13字の法則」（元の論文を確かめられていない）。

## アイコン

原文は [icons.md](icons.md) の2・3・8にリンクした。要旨や紹介文だけのもの（Android市場の分析、ゲーム68個の調査、上位アプリの共通点）は、本文にその旨を書いた。開けなかったもの: デザイナー調査2026（Wiley）、背景と印象の実験（ScienceDirect）、アイコン変更後の認識調査（Medium）、大きさの比較テスト（Exobyte）。数字は使っていない。

アイコンを作る会社の調査（AI Icon Creator）は、方法とデータを公開しているので使った。同じ種類の会社でも、件数や条件が書かれていない「◯%増」は使わない。

## 外部（段3）

| 場所 | 使いどころ | 気をつけること |
|---|---|---|
| [RevenueCat](https://www.revenuecat.com/state-of-subscription-apps) | 課金の割合、継続、無料体験 | サブスク中心。日本だけの数字はほぼない |
| [ConsultMyApp](https://www.consultmyapp.com/blog/-is-apple-now-indexing-screenshot-titles-on-the-app-store) | 画像の文字の検証 | 8本だけ、米国、2025年6月 |
| [Appfigures](https://appfigures.com/resources) | 順位の変化の速報 | 道具を売る会社。推測と確認済みを分けて読む |
| [Qiita](https://qiita.com/tags/aso)・[Zenn](https://zenn.dev/topics/aso)・note | 日本の個人開発の実測 | 1人の報告。複数の変更が混ざる |

## 更新の手順

3か月ごと、または大きな更新の前に行う。

1. 公式の「新機能」「お知らせ」「検索の仕組み」を開き、aso.md の6、design.md の7、screenshots.md の8と違うところを直す。
2. `keyword_suggest.py` と `keyword_check.py` で、狙う語の候補と順位を取り直す。
3. 外部の記事は、日付、件数、比べ方が書かれているものだけを読む。原文を開けなかったものは「未確認」と書き、数字は使わない。
4. 新しい説は、手元で確かめられる形にする。例: 英語の欄が効くかは、対応していない言語の名前と比べて確かめた（aso.md の9）。
5. 直したファイルの日付を更新する。
