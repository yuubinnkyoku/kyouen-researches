---
claim_id: claim-2026-12-27-0245z-fit-body-promotion
session: 2026-12-27 0245Z fastlane
status: CLOSED
created: 2026-12-27
items: [K3508, K1258, K3487, K3488, K3489, K3491, K3493]
---

# claim: fit正本≡ボディ恒等 (cand_y == bodyFor(y), y=23..28) と6 fit項目のobserved→proved昇格

## 目標

2トークン族で唯一observedのままのfit正本6項目（K1258 y=23・K3487-fit y=24・
K3488 y=25・K3489 y=26・K3491 y=27・K3493 y=28）を、K3502（H=bodyFor(y)全称・
proved）と組み合わせた恒等証明でobserved→proved昇格させる。長期レーンの
y=23全称証明（C-check電池）とは独立のbody経由短絡ルート。

## 主張（コードレベル恒等・全入力）

1. **y=24..28**: 出版fit正本cand24.js..cand28.jsのinT_y/inP_yブロック（B子交差
   コピー含む20対）・ヘルパー(qOdd/odd/bk)・wrapperが、K3507検証器の
   makeOdd/makeEven内部ブロック・ヘルパー・wrapperと正規化テキスト恒等
   （Y→リテラル置換・空白正規化・inT<Y>/inP<Y>改名後バイト一致）。
   同一言語内バイト恒等 → 全入力で関数として恒等。
2. **y=23**: cand23.py（Python）とmakeOdd(23)（JavaScript）の正規化AST構造恒等
   （verify_cand23py_identity.js）。変換は意味保存のみ。唯一の等価規則
   (d+3Y)//2 ≡ (d+3Y)/2 は両ソースで(d+3Y)%4∈{0,2}ガードに隣接（被除数偶）し、
   発火回数2を厳密gate。else平坦化はthen枝return完備性を機械検証後のみ適用。
   qOdd・bk・inT・inP・wrapper全IDENTICAL・改ざん自己試験3種検知。
3. **推移**: cand_y ≡ bodyFor(y) + K3502 (H = bodyFor(y), 全y>=1) ⟹
   cand_y = H(R;(x,y);z) がy=23..28で全称確定 → 6 fit項目observed→proved。
   非循環: K3502/K3507は生エンジンに対して証明済みでcand_yを参照しない。
   fit正本はbodyForより先に独立fittingで生成済み（2026-11-23/2026-12-26）。

## 補強電池（有限・独立実装・期待値固定・node v22で全PASS）

- P2掃引 10,060,946点 bad 0（dense z=0..80・merge z=90..160 2,201行/族・
  deep z∈{300,700,1500}）。
- P3生エンジンend-to-end（K3507 verbatim・ZS=zmax+2）: y=23 box1 183,483点・
  box2 merge z=48..90 131,150点（うちmerge行107,039点・出版box外の新merge行
  生エンジン証拠）・y=24..28小box。engine vs cand_y・engine vs bodyFor(y)両方bad 0。
- P4 fail-closed改ざん電池: T1 beyond pin検知760・T2 tail閾値検知380・
  T3 pin下限検知6（負d行はz>=y+|d|で初到達・zmax=60が必要）・T5 band下端検知799。
  T4 bandInt境界はbad 0=パリティ遮蔽（奇数Y・照合サイトx偶→境界点が偶条件を
  通過しない・probe gapではないことを切分け・小補題として記録）。
- Python交差検査 (verify_cand23py_grid.py): cand23.py 225,210点 bad 0・
  cand20.py/cand22.py（proved系統・dumpパイプライン対照）442,812点 bad 0。

## エビデンス

- research/experiments/vertical-fiber-fit-body-promotion-20261227/
  (report.md・verify_fit_body_promotion.js・verify_cand23py_identity.js・
  verify_cand23py_grid.py・output/audit.json・output/identity-cand23py.json)
- research/knowledge/items/K3508-fit-body-promotion.md
- 昇格6項目（git blob SHA照合で現行正本から最小編集）:
  K1258・K3487・K3488・K3489・K3491・K3493
- research/log/2026-12-27-fit-body-promotion.md

## 残課題 (次回以降)

- y=29以降のfitは不要（K3502が全yで閉形式を与える）。fit鎖は役割終了。
- K1249（y=1..20全称機体）とボディの記号一致は有限照合課題に格下げ。
- 3トークン以上・固定幅・q点版との接続が次の2トークン系open。
- generated/ と README.md の再生成 (check.py/build.py) は未実行。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending scratch。
