# 期限と提出前の点検（2026年12月27日確認）

## 期限

| 期日 | 内容 | 対象 |
|---|---|---|
| **2027年1月12日** | 年齢区分に加わった2項目「位置の共有（実際の居場所を他の人やグループと共有）」「出会い・恋愛」の有無を申告し終える。2026年11月16日以降は更新の提出時にも必要（[公式](https://developer.apple.com/news/?id=yxkh08us)） | 全アプリ |
| **2027年4月以降の提出** | iPhone Duo用のスクリーンショットが必須（[公式](https://developer.apple.com/news/?id=kkphp5qo)） | 提出する全アプリ |
| 2027年1月1日〜 | カリフォルニア州の年齢確認の仕組み（[公式](https://developer.apple.com/support/age-assurance)）。テキサス州は2026年6月4日〜。日本向けの要件の記載は見当たらない | 米国などで配信する場合 |
| 適用済み | Xcode 26以降とiOS 26 SDKでの提出（2026年4月28日〜）、最低対応版iOS 13以上（同9月9日〜）（[公式](https://developer.apple.com/news/upcoming-requirements/)） | 全アプリ |
| 適用済み | 開発者契約の改定（2026年10月13日）。Account Holderが同意する（[公式](https://developer.apple.com/news/?id=17mwd36z)） | 全員 |
| 適用済み | EUで配信するなら、事業者にあたるかどうかの申告（[公式](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements)） | EUで配信する場合 |

毎月1回、[今後の要件](https://developer.apple.com/news/upcoming-requirements/)と[ニュース](https://developer.apple.com/news/)を見る。

**放置の期限:** 3年間更新がなく、12か月のダウンロードがほぼ無いアプリは削除の候補になり、通知から90日以内の更新を求められる。起動時に落ちるアプリは直ちに削除される（[公式](https://developer.apple.com/support/app-store-improvements/)）。

## 提出前の点検表

**動作**
- [ ] TestFlight版を実機に入れ、初回起動・主な操作・終了後の再起動を通した
- [ ] 前の版から上書きし、データが残っている（新規インストールだけで済ませない）
- [ ] 通信なし、許可を全部断った状態、空のデータ、大量のデータでも落ちない
- [ ] 仮の文章、押せないボタン、切れたリンクがない

**お金**
- [ ] 購入、購入のキャンセル、復元、返金後の状態を試した
- [ ] 買う前に、価格・期間・何が増えるかが見える。課金アイテムも審査に出した

**申告と書類**
- [ ] 年齢区分の新しい2項目に答えた
- [ ] プライバシーポリシーが、App Store Connectとアプリ内の両方から開ける
- [ ] ストアの「アプリのプライバシー」、ポリシー、実際に入れたSDKの動きの3つが一致する
- [ ] 許可を求める文に、何のために使うかを具体的に書いた。理由の申告が必要なAPIを使うなら、プライバシーマニフェストに書いた
- [ ] 使っているSDKを[Appleの対象一覧](https://developer.apple.com/support/third-party-SDK-requirements/)と照らし、載っているものはマニフェスト付きの版にした（完成品のファイルとして組み込む場合は署名も必要）
- [ ] サポートのページが開け、連絡手段がある

**審査メモ**
- [ ] 新しい機能を具体的に書いた。「不具合修正」だけで新機能を隠していない
- [ ] 特別な手順（場所に近づく、期限の日になる等）が必要な機能は、試し方か動画を付けた

**公開**
- [ ] 通常の更新では段階公開を選んだ。データが消える・起動しないなど急ぐ修正は、早く全員に届ける方を優先して決めた
- [ ] 掲載文とスクリーンショットが今の画面と合う（`app-store-description` で点検）
