# 品質（消えない・落ちない・遅くない）

## データを消さない

実用アプリで最も取り返しがつかない失敗。機能より先に確かめる。

1. **保存の形に最初から版番号を付ける。** SwiftDataなら `VersionedSchema` と、版の間の移し方を書く `SchemaMigrationPlan`（[公式](https://developer.apple.com/documentation/swiftdata/schemamigrationplan)）。
2. **変更は、足すだけを基本にする。** 新しい項目は省略可か初期値あり。項目名の変更は別の項目の追加と扱われうるので、元の名前を指定する。
3. **公開中の全ての版から上書きして試す。** 各版の実データを入れた保存ファイルを取っておき、毎回通す。
4. **iCloud同期を使うなら最初から制約に合わせる。** 「重複なし」の指定や、省略できない関係は使えない（[公式](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices)）。本番に出したCloudKitの形は、後から消したり変えたりできないものとして設計する。
5. **保存に失敗したら知らせる。** 開けなかったときに、黙って空の状態で始めない。元のファイルを残し、問い合わせに進めるようにする。
6. **書き出しと、復旧用のバックアップを分ける。** CSVは見る・移すためのもの。「復元できる」と言うなら、読み込み直して、画像、つながり、古い形式まで元に戻ることを試す。
7. 同期は、同時の編集、通信なし、サインアウト、容量不足、共有の解除を試す。実機が1台なら、衝突と失敗を起こす単体テスト、シミュレータ、実機1台で進め、**端末間の同期で確かめられなかった範囲を書き残す**。

## 落ちない・遅くない

- XcodeのOrganizerで、クラッシュ、固まり、起動時間、電池、強制終了を版ごとに見る（公式：[起動時間](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)、[終了の理由](https://developer.apple.com/documentation/xcode/reduce-terminations-in-your-app)）。利用者が少ないと数字が出ないことがある。その場合は、古い機種の実機とTestFlightの報告で見る。
- 起動時は、最初の画面に要るものだけを読む。通信、集計、広告の準備は後に回す。
- 開発中のビルドだけで確かめない。最適化された版で動きが変わることがある。
- 1,000件入れて、開く・探す・並べ替え・消すを試す。

## ウィジェット

よく見られるもので、更新は1日40〜70回ほど（おおむね15〜60分に1回）が目安（[公式](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date)）。秒を数える表示は、更新でなくシステムの時計表示を使う。アプリでデータを変えたら、その場で更新を頼む。

## タイマー

裏で動き続けることを前提にしない。**終わる時刻を保存し、表示のたびに今との差を計算する。** 終わりの合図は通知かAlarmKitで予約する。途中で止める、時計を変える、再起動する、電話が来る、の4つを試す。

## 安全

- パスワードや鍵はキーチェーンに置く。設定の保存場所（UserDefaults）やソースに書かない。
- AIなどのAPIキーをアプリに入れない。取り出せるものと考え、自分のサーバーを間に置く。
- 点検の項目は [OWASP MASVS](https://mas.owasp.org/MASVS/)（保存、暗号、認証、通信、OSとの連携、コード、改ざん対策、プライバシー）を使う。

## AIに書かせたコードの点検

動いて見えても、次は人が確かめる：データの移行、購入と復元、通知の予約と取り消し、許可を断られた時、削除、送信先、足されたライブラリの出どころと利用条件、鍵の直書き。直した範囲以外が変わっていないか、差分を読む。

## 公開と戻し方

- TestFlightは外部の人を1万人まで招ける。最初のビルドは審査がある（[公式](https://developer.apple.com/testflight/)）。知らない人に、一番多い操作を黙ってやってもらう。
- **App Storeは前の版に戻せない。** 通常の更新は[段階公開](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases)にする。自動更新の人へ1日目1%、2%、5%、10%、20%、50%、7日目100%と広がり、合計30日まで止められる。手動で更新する人には最初から届く。
- 保存の形を変える更新と、見た目を変える更新を同じ版にまとめない。

## アクセシビリティの表示

ストアには、読み上げ、文字の拡大、暗い表示、色だけに頼らない表示、十分な明暗差、動きを減らす、などの対応を申告する欄がある（[公式](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels)）。主な操作が全部できると確かめたものだけ申告する。画面側の直し方は `ios-app-ui`。
