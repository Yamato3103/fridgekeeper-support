# 出典と、確認できていないこと

確認日は2026年12月27日。本文中のリンクは、断りがない限り原文を開いて確かめた。

## 種類ごとの重み

- **公式（Apple、Google、Firebase）**：規則と仕様。最も新しいものを優先。
- **公的機関（消費者庁、総務省、国税庁、特許庁、個人情報保護委員会）**：一般的な説明。個別の結論ではない。
- **2026年12月に足した公式資料**：新設の[App Review Help](https://developer.apple.com/help/app-review/)（画像、まね、許可の文、不具合修正の先行承認、状態の見方）、[App Store Connectのリリースノート](https://developer.apple.com/help/app-store-connect/release-notes/)、WWDC26のUIKitの講座。役所は個人情報保護委員会の公布資料と、消費者庁の中間取りまとめ。
- **2026年12月に足したWWDC26の相談会・講座**：[App Store](https://developer.apple.com/videos/play/wwdc2026/8010/)、[SwiftData](https://developer.apple.com/videos/play/wwdc2026/8017/)、[性能](https://developer.apple.com/videos/play/wwdc2026/8003/)、[SwiftUI](https://developer.apple.com/videos/play/wwdc2026/8006/)、[SwiftDataの新機能](https://developer.apple.com/videos/play/wwdc2026/274/)の文字起こしと、iOS 27〜27.4のリリースノート。担当者の助言で、規則の文ではない。
- **研究**：節酒アプリの通知試験（JMIR 2023、英国の成人350人ほか）。要旨を確認。用途も国も違う。
- **業界調査**：RevenueCat 2026（同社を使うアプリだけ）、あるる調査（300人）。因果は分からない。
- **個人の報告**：収益公開1件。4.3と4.2.6の一斉却下は、開発会社の記事がフォーラムの投稿を引用したもので、元の投稿は読めていない。
- **自作6本**：[オニリマ](https://apps.apple.com/jp/app/id6792190357)、[スポットキーパー](https://apps.apple.com/jp/app/id6813890812)、[冷蔵庫キーパー](https://apps.apple.com/jp/app/id6792308089)、[One Step](https://apps.apple.com/jp/app/id6822746128)、[カイモノート](https://apps.apple.com/jp/app/id6841243773)、[次これ](https://apps.apple.com/jp/app/id6850692692)の日本のストアページ。
- 全体をCodexに点検してもらい、11件を反映した。

## 本文を読めていない、または弱い根拠

- 通知の2026年の試験（小児がんの症状記録、19人の交互比較）は、出版元のページが自動の読み取りを受け付けず、数字を確かめられなかったので本文に入れていない。
- レビュー依頼：Jung他（2023年）は要旨と検索結果だけで確認し、増減の数字は載せていない。Brandes他は学会の草稿、Steamの研究は公開前の原稿（要旨と一部を確認）。App Storeで時期や頻度を無作為に比べた実験は見つからなかった。
- 総務省のプライバシーの指針（PDF）は、検索結果の抜粋だけで確認した。
- ローカル通知64件は、旧APIの公式説明による。新しいAPIの文書に同じ数字は見つからなかった。実機で確かめる。
- SwiftDataで名前を変える時の動き、CloudKitの本番の形を戻せないことは、開発者の解説による。公開前に試す。
- 指針4.3で却下された人の体験談は少数で、答えれば必ず通るという根拠にはしていない。
- アプリ内課金と特定商取引法の表示義務の関係、端末内だけで動くアプリへの外部送信の決まりの適用は、公的な明文を見つけられなかった。
- 継続率の業界平均は、二次資料どうしが食い違うため載せていない。
- RevenueCatの Productivity の月額・年額の比率は、同じ報告の中で記述が食い違うため使っていない。

## 更新のしかた

年4回と、Appleの発表（6月、9月）の後に、calendar.md と money.md から見直す。変えたら確認日も直す。
