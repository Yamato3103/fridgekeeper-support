# レビュー（評価）のお願い: いつ、何回、どう出すか

確認日 2026年12月27日。App Store向け。

## 結論

- **いつ**: 主な用事を**やり終えて、手が止まった時**。起動直後、初回の案内中、作業の途中では出さない。
- **初回**: 主な用事を、**別々の3日で**終えた時から（週1回ほどしか使わないアプリは2日）。【目安】
- **間隔**: 前回から**125日以上**（1年に最大3回に収まる）、同じ版では1回だけ、前回の後にさらに3日成功してから。【目安】公式は「1〜2週間以上空けることを検討」と勧めているだけだが、しつこいという低評価が実際にあるので長く取る。
- **方法**: iOSの標準画面だけ。自作の「星をください」画面は使わない。
- **最適な回数や日数を示す、App Storeでの厳密な実験は見つからなかった。** 上の数字は公式の例と事例から決めた出発点で、自分のアプリで比べて直す。

## 守る決まり【公式】

| 決まり | 出典 |
|---|---|
| 標準の画面を使う。自作の評価依頼は認められない | [審査指針 5.6.1](https://developer.apple.com/app-store/review/guidelines/) |
| 評価しないと使えない作りにしない | 同 3.2.2(x) |
| 報酬付き、選別した（filtered）、偽の評価で操作しない。登録の取り消しもありうる | 同 3 |
| 表示は365日で最大3回。評価済みの人には、新しい版で、かつ前の評価から365日を過ぎた時だけ | [StoreKit](https://developer.apple.com/documentation/storekit/requestreviewaction) |
| 起動直後に出さない。ボタンを押した結果として呼ばない（出ないことがあるため） | [出し方の説明](https://developer.apple.com/documentation/storekit/requesting-app-store-reviews) |
| 初回起動や案内中は避ける。1〜2週間以上空けることを検討し、さらに使ってもらってから | [HIG](https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews) |

- 利用者は、端末の設定で全アプリの依頼を止められる。**呼んでも出たかどうか、評価されたかはアプリから分からない。**
- Appleの見本コードの条件は「一連の作業を4回完了」「この版でまだ頼んでいない」「完了画面で2秒待つ」。4回は任意の数だと書かれている。
- Androidでは上限の数は非公開。依頼の前や途中で「気に入りましたか？」「星5を付けますか？」と聞くことを禁じている（[Google](https://developer.android.com/guide/playcore/in-app-review)）。iPhoneでも、満足した人だけを通す質問は「選別した評価」と見られるおそれがあるので置かない。Appleの条文にこの方式を名指しした文はないが、「肯定した人にだけ依頼を出す作りで却下された」という開発者の[コメント](https://mrmjop.medium.com/app-ratings-and-reviews-for-ios-with-swift-668274524ecc)が1件ある（2021年。検索結果で見ただけで、却下の原文は未確認）。

## 研究と事例から分かること

**早い方がよいか、待つ方がよいか — 答えは割れている**

| 根拠 | 内容 | 重み |
|---|---|---|
| [韓国の通販での無作為実験](https://journals.sagepub.com/doi/abs/10.1177/00222429221143329)（Jung他 2023、30万人超） | 直後の催促は、催促なしより投稿を**減らし**、遅い催促は増やした。星の数や長さはほぼ変わらない | 強い。ただし**検索結果に出た要旨だけ確認**、アプリではない |
| [旅行サイトの実験](https://conference.nber.org/confer/2019/DTs19/Dina2.pdf)（Brandes他、草稿） | 旅行終了の1日後のメールで投稿率20%、9日後では16%。遅いほど**減った** | 強い。アプリではない |
| [Steamの評価依頼](https://arxiv.org/abs/2611.02623)（2,160万件） | 約3時間遊んだ後の依頼で、件数は約4倍、好評の割合の伸びは6.6ポイント。一方、評価の点数は不満の変化を映しにくくなった | 中〜強。PCゲーム、査読状況は未確認 |
| [Appbot創業者の自作2本](https://appbot.co/blog/app-ratings-reviews-strategy-experiment/)（2023年） | 「数回使った後」から「1回終えた後」に早めると、1本は月の評価数が4倍以上、平均星はほぼ同じ | 弱い。前後の比較だけ、評価分析の会社 |
| [同じ人の続報](https://appbot.co/blog/prompting-for-ratings-prompt-early-or-wait/)（2025年） | さらに早めて「初回案内の最後」にすると、増える速さが**大きく落ちた**。運動を1回終えた後の方がよかった | 弱い。同上 |
| [買い物リスト Shopping UK](https://medium.com/shopping-uk-app/how-i-doubled-the-number-of-app-store-ratings-for-my-ios-app-in-a-week-523c27346e5b)（2018年、個人開発）※ | 入れて10日間は出さず、**全項目にチェックが付いた時**に依頼。1週間で評価が70→143件、平均4.5→4.8 | 弱い。前後の比較だけで、不具合の修正と同時 |
| [GOOD TIME](https://appmarketinglabo.net/nagisa-aso/)（Nagisa、2015年）※ | 依頼を4か所で順に試し、「動画を見終えた後」が件数・星とも上位。場所によって平均が約1つ違った | 弱い。時期をずらした比較で、今の標準画面より前。記事中の報酬付き施策は今は不可 |
| [サイボウズ Office](https://note.com/cybozu_design/n/n51feb0698de2) | 約200件・平均2.0前後 → iOS版は2年で1万件以上・4.4。完了がはっきりした操作の直後に組み込み、区切りの曖昧な閲覧は外した | 弱い。同時に行った改善と分けられない |
| [Classi](https://tech.classi.jp/entry/in-app-review) | 要望の多かった機能を5回使った後に依頼し、Android版は1.8→3.7。**iOS版では大きな変化なし** | 弱い。新機能の効果と混ざる |

※は2026年12月にCodexが本文を確認したもの。このスキルの作成者は原文を開いていない。

**読み取れること**: 「何日待つか」より「**価値を1回は味わった後か**」が効きそう。厳しい条件を重ねすぎると、誰にも出ないまま終わる。評価がまだ数件のアプリでは、平均を守るより件数を増やす方を優先してよい。

**星だけでダウンロードが大きく伸びるとは限らない。** Google Playの50万本超・42日分の研究では、表示される平均星の順位が10ポイント上がるとダウンロードは約3%増、表示されるダウンロード数の順位が10ポイント上がると約25%増だった（[Engström・Forsell 2018](https://ideas.repec.org/a/eee/jeborg/v150y2018icp43-61.html)、要旨だけ確認、10年以上前のAndroidのデータ）。一方、Appleは検索順位の要素に、ダウンロードと並べて評価・レビューの数と質を挙げている（[公式](https://developer.apple.com/app-store/discoverability/)、重みは非公開）。「何件で何位上がる」は分からない。評価集めは土台で、見つけてもらう工夫の代わりにはならない。

**星の平均だけで安心しない。** 依頼で集めた評価は、続けて使う満足した人に偏る。不具合は、口コミの文章、問い合わせ、クラッシュの記録で見る。

## 嫌われる出し方（口コミから）

2026年12月、130本の新しい口コミ19,173件を語句で探すと、アプリの評価依頼への不満は十数件だった。件数は少ないが、**好きなアプリの星をわざと下げる**動機になっていた（要約）。

- 起動してすぐ注文したいのに、レビューを求められる（星1）
- 新しい注文の途中に割り込む。注文が終わった後にしてほしい（星2）
- まだ使い始めてもいないのに評価を促された（星1が2件、同じアプリ）
- 「一番好きなタイマー」だが、毎回求められるのがうるさい（星1で投稿）
- 頼まれるたびに最低評価にしている（別々のアプリで2件）
- 低い星を付けたらすぐまた出て、星5にしたら出なくなった（星1）

## 出す条件

すべて満たした時だけ呼ぶ。

1. 主な用事を終えた日が3日ある（同じ日は何回でも1日と数える。試しただけの人を除ける）
2. 2回目以降は、前回の依頼の**後に**あらためて3日
3. 前回呼んでから125日以上、かつこの版で未実施
4. 今日、エラー、購入の失敗、復元、課金画面の表示がない
5. 完了が画面に出て2秒たち、その間に次の操作をしていない

4は**時期をずらす**ためのもので、不満のある人を永久に除く条件にはしない。満足度を聞いて振り分けない。

28日たってもほとんど呼ばれないなら、3日→2日へ緩める。

```swift
import SwiftUI
import StoreKit

struct ReviewGate {
    var neededDays = 3
    var intervalDays = 125
    let store = UserDefaults.standard
    let calendar = Calendar.current

    /// 保存や完了が確定した処理の中で呼ぶ（画面を表示した時ではない）。
    func recordSuccess(now: Date = .now) {
        if let last = store.object(forKey: "review.lastSuccess") as? Date,
           calendar.isDate(last, inSameDayAs: now) { return }
        store.set(now, forKey: "review.lastSuccess")
        store.set(store.integer(forKey: "review.successDays") + 1, forKey: "review.successDays")
    }

    func canAsk(version: String, now: Date = .now) -> Bool {
        guard store.integer(forKey: "review.successDays") >= neededDays,
              store.string(forKey: "review.lastVersion") != version else { return false }
        guard let last = store.object(forKey: "review.lastAsk") as? Date else { return true }
        return (calendar.dateComponents([.day], from: last, to: now).day ?? 0) >= intervalDays
    }

    func markAsked(version: String, now: Date = .now) {
        store.set(now, forKey: "review.lastAsk")
        store.set(version, forKey: "review.lastVersion")
        store.set(0, forKey: "review.successDays") // 次は、あらためて成功を数える
    }
}

struct FinishedView: View {
    @Environment(\.requestReview) private var requestReview
    let version: String
    /// 今もこの画面で手が止まっていて、今日は不具合も課金画面もないか。最新の状態を返す。
    let isCalm: @MainActor () -> Bool
    private let gate = ReviewGate()

    var body: some View {
        Text("完了しました")
            .task {
                guard isCalm(), gate.canAsk(version: version) else { return }
                do { try await Task.sleep(for: .seconds(2)) } catch { return } // 画面を離れたら中止
                guard isCalm(), gate.canAsk(version: version) else { return } // 待った後にもう一度
                requestReview()
                gate.markAsked(version: version)
            }
    }
}
```

iOS 16以降用。Macの型チェックは通った（Swift 5・6、iOS 16.0、2026年12月）。**動作は未確認**なので、入れたら下の「確かめ方」を行う。`isCalm` の中身は各アプリで書く。依頼を出す画面は1か所に絞る。既に使っている人は、更新後の最初の成功から数え始める。

## いつでも書ける入口も置く

設定画面に「レビューを書く」（`https://apps.apple.com/app/idアプリID?action=write-review`）と「困っています」（問い合わせ）を並べる。前者は標準の依頼と別物で、押せば必ずストアが開く。不満の人にも両方見せる。

## 公開中の6本での場面【目安】

画面の画像とストアの説明から考えた案。コードは未確認。

| アプリ | 数える「成功」（1日1回） | 出す場面 | 出さない場面 |
|---|---|---|---|
| 冷蔵庫キーパー | 期限のある食材を使い切った日 | 一覧に戻って落ち着いた時 | 登録の途中、期限切れを捨てた時、買い物中 |
| カイモノート | リストを最後まで終えた日 | 全部にチェックが付き、2秒手が止まった時（上のShopping UKと同じ場面）。レジ前で邪魔という声が出たら、片付けた後へ移す | チェックの途中、共有の設定中 |
| オニリマ | 今日の分をすべて終えた日 | アプリ内の一覧が空になった時 | 通知を鳴らしている間、通知から開いた直後 |
| スポットキーパー | 場所を記録した日 | 保存して地図に戻った後 | 位置の許可の前後、写真を選ぶ途中 |
| One Step | 集中を1回終えて記録した日 | 記録の画面で手が止まった時 | 集中・休憩の計測中、試験の前日と当日 |
| 次これ | ルーティンを最後まで終えた日 | 完了のまとめ画面 | 実行中、途中で終了した時。朝の支度中は急いでいるので、画面にとどまった時だけ |

週1回ほどしか成功しないアプリ（スポットキーパーなど）は2日から始める。

## 確かめ方

- 開発中は必ず表示される。**TestFlightでは何も出ない**ので、不具合と間違えない。
- 日付と版を変えて、1日目、2日目、3日目、同じ日に3回、124日後、125日後、同じ版、エラーの日、待つ間に画面を離れた場合を試す。
- 効果は、入れる前後の28日で「新しい評価の件数 ÷ 使った端末の数」と平均星、しつこいという口コミを比べる。呼んだ回数は端末内で数えられるが、外へ送るなら「データの収集なし」の表示を見直す。
- 一度に変えるのは、場面か回数のどちらか1つ。評価が少ないうちは、1〜2件の差で判断しない。
