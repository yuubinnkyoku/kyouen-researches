---
claim_id: claim-2026-12-27-0200z-descr-body-universal
session: 2026-12-27 0200Z fastlane
status: CLOSED
created: 2026-12-27
items: [K3507]
---

# claim: 記述子=ボディ全称 (descrFam=bodyFor) とK3502の完成

## 目標

K3502 (全y>=1 2トークン閉形式予想) の最後の壁「帰納ステップの変換
descrFam(f)=bodyFor(f) の全称化 (f>=2、全行 d=-f..f+1)」を手証明で閉じ、
K3502を予想から定理へ昇格させる。

## 主張 (全称・手証明)

1. **定理U**: 全f>=1・全行d∈[-f,f+1] (対角・ラダー・band)・全z>=0 (x=z+d>=1)・
   全R>=0 で descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z,x,R)。
   証明は行種別×zp×f偶奇の場合分けによる値2集合 (T-ladder/pin/対角cap/band帯)・
   値1集合 (bk/拡張k-th/bandInt/tail) の照合。非自明点: pin範囲補題 (makeEvenの
   d制限はf偶ではmod 4合同条件で実効一致)、band行tailのx偶奇はパリティ連鎖
   x=z+f+1で自動充足、makeEven band上限x+fはx+f奇で実効x+f-1。
2. **系U2 (K3502完成)**: s=x+y+z強帰納+R帰納で全y>=1・全x>=y・全z>=0・全R>=0で
   H(R;(x,y);z) = bodyFor(y)(z,x,R)。子はA/B/Cすべてs-1に減少し、子ボディ値=
   子記述子値 (定理U・K3506・定義的P_S・K3504・K3505) をK3503定理1..8の記述子
   レベル恒等式に接続し、親のdescrFamを定理UでbodyForに戻す。基底y=1はK3505系A2。
3. K3502はprovedへ昇格、K3490 (y>=21量化) はK3502の系としてproved。
   2トークン残余ゲーム族が全y>=1で閉形式解決。

## 独立性・健全性の根拠

- 定理Uは手証明 (全称)。機械監査は手証明から独立の実装で、descrFam/makeOdd/
  makeEven/descrChildren/makeEngine はrepo正本 (verify_family1_bridge.js・
  verify_all_y_census.js・verify_ladder_rows.js・cand26.js) からverbatimで
  スライスしdiff一致を確認済み。検証器は期待値固定でPASS。
- ネイティブ node v22.23.5 で実行、決定性、計196,569,239照合点 bad 0:
  U1密掃引f=1..60全行 5,054,420点 / U2疎広域f=1..100全行 33,601,530点 /
  U3生エンジンend-to-end f=2..10全行 103,323点 (descrFam・bodyFor両方と照合) /
  U4 pin範囲f=1..200両zp 400ケース / U5大f標本f∈{100,...,10000} 157,640,721点 /
  U6記述子恒等式再錠y=2..16 169,245点。
- U3は生エンジン (二トークン再帰) とのend-to-end照合で、記述子・ボディ両経路の
  独立性を同時に検証する。

## エビデンス

- research/experiments/vertical-fiber-descr-body-universal-20261227/
  (report.md・verify_descr_body_universal.js・output/audit.json)
- research/knowledge/items/K3507-descr-body-universal.md
- research/knowledge/items/K3502-all-y-two-token-closed-form-conjecture.md (proved昇格)
- research/knowledge/items/K3490-general-y-two-token-closed-form-conjecture.md (proved昇格)
- research/log/2026-12-27-descr-body-universal.md

## 残課題 (次回以降)

- K1249 (y=1..20全称機体) とボディの記号一致は、K3502証明により全y>=1で
  ボディ=真理が出たので有限照合課題に格下げ。
- generated/ と README.md の再生成 (check.py/build.py) は未実行。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
