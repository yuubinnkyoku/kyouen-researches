# 2026-12-17 1800z 長期レーン: band3残り + tier4x残り攻略（m=65-on-65 canon grind）

## 経緯と主張

- 18:04Z開始。最新main（HEAD cb716798・18:06:06Z merge round 143）で帯別状況を確認:
  - 稼働中: 1600z=band4lo 74/208（18:03Z push 8）・1645z=whale 19+269410（18:04Z）・
    1720z=whale 269412+269414（18:05Z push 4）。
  - 1545z=tier5 3/95（最終push 17:22:54Z・45分無push・稼働不明）→ 着手せず。
  - **1230z=band3 67/125（14時台で終了）・1445z=tier4x 12/79（15:38Zで終了）は
    どのセッションも継続していない**ため、両帯の残り（58+67軌道）を本セッションが取得。
  - whale 269416（1720z READMEの次の未主張候補）は本セッションでは着手しない
    （稼働中の1645z/1720zレーンの完了後に取得されるのが自然な順序）。
- 帳簿上の未完了帯は本セッション取得分で(0,1e11]の全帯が何らかのレーンに紐づく。
  残る大口はtier5（1545z系）とwhale帯（残作業の約98%）。

## 再構築・ゲート（すべて公刊値と一致）

- canon65.js sha256 451556e1…（113,635B）・census65on65 8df102ba…（565,278行・172秒）・
  plan65 08ae539a…（71,571軌道・sumRepE 2,109,423,046,364,023）。
- 公刊record: band3 67件（全complete・帯内・重複なし）・tier4x 12件（同）。
- ゲート rep 273223: leaves/closed/closedMultSum/cyclic 全フィールド公刊値一致・
  2回実行byte-identical（sha256 8f2ca366…・1720z公刊gateと同一SHA）。
  nodes差744（0.00017%）はslice/run会計差（既知・証明値無影響）。

## 実行

- 2レーン（laneA 63軌道・laneB 62軌道・band3残りを先にe昇順）・
  canon-slice65 --thresh 1e9 --budget-ms 300000・自動resume。
- 進捗push間隔は15〜20分を目安とする（1530z教訓）。

## 進捗

- 18:16Z: claim push（commit 0ea4a386）。
- 18:26Z: 進捗push 2（commit 3d4387b3・band3 77/125・新規10・same-e検証3クラスタ7,241 split一致）。
- 18:46Z: 進捗push 3（commit 4d3b4424・band3 100/125・新規33・same-e検証9クラスタ23,003 split一致）。
- **~19:10Z: 環境リセット（本日7回目）**でローカル全喪失。push 3後の22軌道ぶんの
  完了record（未push）と進行中3軌道ぶんの窓を喪失。証明値の損失ゼロ
  （100軌道分は出版済み）。公刊blobから全再構築（engine/census/plan全SHA一致）し
  19:14Zに2レーンgrind再開（band3残り25+tier4x残り67）。
- 19:15Z: 復旧記録push（commit 07698d0f）。
- 19:40Z: **band3完走・125/125軌道・全cyclic 0（帯閉鎖）**。進捗push 5。
  sumClosed=855,333,000・sumClosedMultSum=922,196,645・sumLeaves=71,899,452,792。
  same-e検証: 復旧後sliceで4クラスタ130ペア・共通split 55,388全一致（16軌道クラスタで120ペア）。
  tier4x（残り67軌道）grind継続中。

## エピステミック状態

- 11×11 空盤は **UNKNOWN のまま**。maxCircle(65)<=64 は open。本セッションの記録は
  証明基盤（m=65-on-65 grind）の進捗であり勝敗の断定要素を含まない。verdicts 不消費。
- 未完のスライスレコードは証明値でない。完了時のみ集計を証明値として扱う。
- check.py/build.py未実施（repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。
