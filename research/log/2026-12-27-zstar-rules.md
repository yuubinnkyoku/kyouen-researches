# 2026-12-27 0445z 高速レーン第3キット: ZSTAR RULES (K3513)

## 選定

第2キット(K3512)の「次の一手」首位だった zstar決定則に着手。K3512 E7の
zstar census（63族・s≤12）を s=13..18 に拡張（計367族・完全census）したところ:

- mixed族（3+トークン・全等でなく・Z0-formでない）は **zstar=s-2m** に
  すべて一致（280族・違反0）。
- zstar=0 の3+トークン族は (w+1,w,w) 型と (w+1,w+1,w) 型に限る
  （s≤18で8族・w=2..5。s=19..23スポットでw=6,7も確認）。
- 全等族は (w^3): dist=2w-2（w≤7）、(w^4): dist=2w-1（w≤6）。
  a≥5は単一閉形式なし（(2^a≥5):4、(3^5):4、(3^6):6、(5^5):8・データのみ）。

この過程で **K3512のERRATUM #2を発見**: K3512初版のproseは z=0 族を
(5,3,3),(6,3,3),(5,4,3),(4,4,4) と記載していたが、これらは実際 dist=6 の
mixed族（zstar=5,6,6,6）。正しい z=0 族は (3,2,2),(3,3,2),(4,3,3),(4,4,3)。
K3512のaudit.json実データ（zstar map）は初版から正しく、解釈文言のみの誤り。
K3512のreport/item/logを本キット出版と同一コミットで訂正した。

## 成果

1. **Z0-CLASSIFICATION（予想）**: zstar=0 ⟺ 2トークン or Z0-form
   (w+1,w,w)/(w+1,w+1,w)。s≤18完全+s≤23スポット。
2. **ZSTAR-2M（予想）**: mixed族 zstar=s-2m（2トークンbodyはXをちょうど
   行 [s-2m,s] で支配）。s≤18完全（280族）+s≤23スポット。
   K3512 E3のband観測はm≥2での系、E3b補題（has-1全1族・行s-1のR=s+2逸脱・
   PROVED）がm=1境界に対応。K3511降下プログラム（レベルk制約）への直接入力
   （m≥kなら行s-1..s-kは2トークンで計算可能）。
3. **ALL-EQ-3/4（予想）**: (w^3): 2w-2（w=2..7）、(w^4): 2w-1（w=2..6）。
4. **band端構造（データ）**: 行 zstar-1 の失敗は1-5点と小さい
   （{1:2, 2:14, 3:23, 4:28, 5:12}・s≤14・79族）。1点失敗は (2,2,2),
   (2,2,2,2) のみ。端行の逸脱位置の一般形（E3bのmixed版）が証明ルート候補。

## 検証（verify.js・ALL-PASS・決定的）

S0 エンジン交差 11,410点（vs K0832 v・vs K3509 CF・engine.jsは出版blobと
byte一致）・S1 完全census 367族（Z0分類違反0・ZSTAR-2M違反0・全等dist表）・
S2 スポット17族（s=19..25）・S3 端構造79族・TAMPER 2種全検知
（誤規則2m-1: 280/280違反・Z0-form除外: 8/8違反）・fail-closed。
決定性: audit.json 2回実行 byte-identical
（sha256 7053a0a048de89dad51a26e6ee8ea3ef9f519e4549d602380baa1b0edd4b3f31）。

## 出版

- 実験: research/experiments/zstar-rules-0445z-20261227/
  (verify.js, report.md, engine.js, vtoken.js, cf.js, MANIFEST-sha256, output/audit.json)
- 知識: research/knowledge/items/K3513-zstar-rules.md (status: conjectured)
- K3512のreport/item/log: ERRATUM #2訂正を同コミットで反映
- 1コミットでmainへ直接反映。

## 教訓・備考

- **proseと実データの照合**: ERRATUM #2は「census結果の解釈文言」を
  実データ（audit.jsonのzstar map）と突き合わせて初めて発見された。
  第1キット(K3510)のD3 censusを0505zが引用・消費した際にもし誤記が
  あれば伝播していた。数値の正本は常にaudit側に置く運用が効いた。
- 拡張censusは軽量（367族・数分）で、s≤18というK3510/K3511と同じscopeに
  揃えたことで「s≤18完全検証」という強い表明が可能になった。
- 標準11×11の空盤UNKNOWN不変・verdicts不消費 (adoption-pending)。
- check.py/build.py 未実行（慣例開示）。実行環境はスケジュール実行でPC到達不可。

## 次の一手

1. band端の逸脱位置の一般形（E3b補題のmixed版・S3の1-5点失敗の特徴付け）。
   決まればZSTAR-2Mの帰納証明が見込める。
2. a≥5 全等族の閉形式（(3^5):4 vs (3^6):6 の分岐条件）。
3. has-1非全1族のband（行 s-2 の走査・2m規則のm=1版があるか）。
4. K3511降下プログラムのレベルk制約一般形へのZSTAR-2Mの適用
   （m≥kなら2トークン側で閉じる範囲の明示化）。
