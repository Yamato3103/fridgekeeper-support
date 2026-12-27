# 期限と提出前の点検（2026年12月27日確認）

## 期限

| 期日 | 内容 | 対象 |
|---|---|---|
| **2027年1月12日** | 年齢区分に加わった2項目「位置の共有（実際の居場所を他の人やグループと共有）」「出会い・恋愛」の有無を申告し終える。2026年11月以降は更新の提出時にも必要（開始日はニュースが16日、リリースノートが19日）（[公式](https://developer.apple.com/news/?id=yxkh08us)） | 全アプリ |
| **2027年4月〜** | **iOS 27 SDK（Xcode 27）以降で作ったものだけ提出できる**（[公式](https://developer.apple.com/news/?id=k1mtkt1k)）。下の「iOS 27 SDKへの移行」を先に済ませる | 更新・新規の全アプリ |
| **2027年4月〜** | iPhone Duo用のスクリーンショットが必須。公式の中で範囲の書き方が違う：[ニュース](https://developer.apple.com/news/?id=kkphp5qo)は「提出する全アプリ」、[仕様](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/)は「iOS 27.1 SDK以降を使うアプリ」。全アプリで要るつもりで用意し、提出画面の表示に従う | 提出するアプリ |
| 2027年初め | On-Demand Resources（後から素材を取り寄せる古い仕組み）を、新規と未使用のアプリは使えなくなる（[公式](https://developer.apple.com/help/app-store-connect/release-notes/)） | 新しく使う場合 |
| 2027年1月1日〜 | カリフォルニア州の年齢確認の仕組み（[公式](https://developer.apple.com/support/age-assurance)）。テキサス州は2026年6月4日〜。日本向けの要件の記載は見当たらない | 米国などで配信する場合 |
| 適用済み | Xcode 26以降とiOS 26 SDKでの提出（2026年4月28日〜）、最低対応版iOS 13以上（同9月9日〜）（[公式](https://developer.apple.com/news/upcoming-requirements/)） | 全アプリ |
| 適用済み | 開発者契約の改定（2026年10月13日）。Account Holderが同意する（[公式](https://developer.apple.com/news/?id=17mwd36z)） | 全員 |
| 適用済み | EUで配信するなら、事業者にあたるかどうかの申告（[公式](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements)） | EUで配信する場合 |

毎月1回、[今後の要件](https://developer.apple.com/news/upcoming-requirements/)と[ニュース](https://developer.apple.com/news/)を見る。

**放置の期限:** 3年間更新がなく、12か月のダウンロードがほぼ無いアプリは削除の候補になり、通知から90日以内の更新を求められる。起動時に落ちるアプリは直ちに削除される（[公式](https://developer.apple.com/support/app-store-improvements/)）。公開中のアプリに問題が見つかったときは、重くなければ14日の猶予、安全や法律の問題はすぐ削除（[公式](https://developer.apple.com/help/app-review/safe-and-trusted-store/app-removals)）。

## iOS 27 SDKへの移行（4月までに）

提出できるかだけでなく、起動と見た目が変わる。期限の直前でなく、小さな更新で先に試す。

1. **起動画面の設定がないと、アップロードで弾かれる。** Info.plistに `UILaunchScreen` か `UILaunchStoryboardName` などが要る（エラー ITMS-90870、[公式](https://developer.apple.com/documentation/technotes/tn3208-preparing-your-apps-launch-screen-to-meet-app-store-requirements)）。新しいSwiftUIのプロジェクトでは、`Generate Info.plist File` と `Launch Screen (Generation)` の設定が有効なら自動で入る。提出するビルドのInfo.plistで確かめる。
2. **古い起動の仕組み（app lifecycle）のままだと、起動しなくなる。** UIKitのアプリは `UISceneDelegate` へ移す（[Apple WWDC26](https://developer.apple.com/videos/play/wwdc2026/278/)）。SwiftUIの `App` で始まるアプリも、UIKitの部分に古い書き方が残っていないか見る。
3. **`UIDesignRequiresCompatibility` は無視される**（[公式](https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility)）。iOS 26の見た目を先送りしていたアプリは、一度に新しい見た目になる。
4. **画面の大きさが使っている途中で変わる。** iPhone Duoの開閉、iPadでの表示、Macへのミラーリング。直し方は `ios-app-ui` の guidelines.md の10。
5. 古いiOSの実機でも、起動・保存・購入・通知を通す。
6. **細かい変更で崩れる所を見る**（[iOS 27](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes)、[27.2](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_2-release-notes)のリリースノート）。
   - `TabView` の選択が、隠したタブを指していると落ちることがある。条件でタブを出し分けているアプリは必ず試す。
   - `canOpenURL:` は非推奨。先に調べず、開いてみて失敗したときの表示を用意する。
   - `statusBarFrame` など古い寸法の値は、使えない値で返ることがある。
   - シートやポップオーバーは、親の `controlSize` などを引き継がない。
   - 選択できる `Text` は範囲で選べるようになった。自作の長押しやドラッグとぶつからないか見る。
   - iOS 27.1以降、`UIView` の既定の余白が0になった。

## Androidにも出すとき（Google Play）

iPhone版だけなら不要。移植を考え始めたら先に見る。

- **新しい個人アカウントは、公開前に12人以上のテスターが14日間続けて参加するテストが必要**（2023年11月13日より後に作ったもの）。その後に申請し、審査がある（[公式](https://support.google.com/googleplay/android-developer/answer/14151465)）。人集めに時間がかかるので、開発の途中から頼んでおく。
- 新規も更新も、Android 16（API 36）以上を対象にしたものだけ提出できる（2026年8月31日〜、[公式](https://support.google.com/googleplay/android-developer/answer/11926878)）。
- 新しい個人アカウントは、Androidの実機を持っていることの確認がある（[公式](https://support.google.com/googleplay/android-developer/answer/10841920)）。
- **2027年2月1日まで**：EU・英国の法律での事業者にあたるかどうかの申告。配信先に関係なく全員。事業者と答えると、個人でも住所と電話番号が公開される（[公式](https://support.google.com/googleplay/android-developer/answer/17594752)）。
- 公開中のアプリは、Play Consoleで登録済みになっているか見る。未登録は世界中で削除の対象（期限は2026年9月30日、99%は自動で登録済み。[公式](https://support.google.com/googleplay/android-developer/answer/17134731)）。
- 2027年1月27日から、位置情報は必要な最小の範囲だけに限られる（[方針の期限表](https://support.google.com/googleplay/android-developer/table/12921780)）。

## 提出前の点検表

**動作**
- [ ] TestFlight版を実機に入れ、初回起動・主な操作・終了後の再起動を通した
- [ ] 前の版から上書きし、データが残っている（新規インストールだけで済ませない）
- [ ] 通信なし、許可を全部断った状態、空のデータ、大量のデータでも落ちない
- [ ] 仮の文章、押せないボタン、切れたリンクがない
- [ ] iPhone専用でも、iPadで開いて崩れない（iPhone特有の機能に頼っていなければiPadにも入れられる。[公式](https://developer.apple.com/help/app-review/before-submitting-for-review/test-compatible-devices)）

**お金**
- [ ] 購入、購入のキャンセル、復元、返金後の状態を試した
- [ ] 買う前に、価格・期間・何が増えるかが見える。課金アイテムも審査に出した

**申告と書類**
- [ ] 年齢区分の新しい2項目に答えた
- [ ] プライバシーポリシーが、App Store Connectとアプリ内の両方から開ける
- [ ] ストアの「アプリのプライバシー」、ポリシー、実際に入れたSDKの動きの3つが一致する
- [ ] 許可を求める文に、何のために使うかを、例を1つ入れて短い1文で書いた。「サービス向上のため」は不可。対応言語ごとに訳した（[公式の良い例と悪い例](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-purpose-strings)）。理由の申告が必要なAPIを使うなら、プライバシーマニフェストに書いた
- [ ] 使っているSDKを[Appleの対象一覧](https://developer.apple.com/support/third-party-SDK-requirements/)と照らし、載っているものはマニフェスト付きの版にした（完成品のファイルとして組み込む場合は署名も必要）
- [ ] サポートのページが開け、連絡手段がある

**審査メモ**
- [ ] 新しい機能を具体的に書いた（日本語でよい）。「不具合修正」だけで新機能を隠していない
- [ ] 特別な手順（場所に近づく、期限の日になる等）が必要な機能は、試し方か動画を付けた
- [ ] 誰のための何のアプリか、試した機種とOS、使っている外部サービス、国による違いの有無を書いた（[公式](https://developer.apple.com/help/app-review/before-submitting-for-review/complete-review)）

**公開**
- [ ] 通常の更新では段階公開を選んだ。データが消える・起動しないなど急ぐ修正は、早く全員に届ける方を優先して決めた
- [ ] 掲載文とスクリーンショットが今の画面と合い、**半分より多くの画像が使用中の画面**になっている（`app-store-description` で点検）
