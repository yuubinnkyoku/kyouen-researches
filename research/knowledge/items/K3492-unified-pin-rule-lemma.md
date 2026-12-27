---
id: K3492
title: "統一pin規則補題（偶数y系ボディのpin d範囲制限はvacuous・両ボディのpin規則が文字通り同一形に統一・手証明+機械確認）"
kind: lemma
status: proved
topics: [grundy, residual-games]
aliases:
  - "unified pin rule lemma: for even Y, the published even-y body pin d-range restrictions (z-odd d in [-Y+4,Y], z-even d in [-Y+2,Y-2]) are implied by the mod-4 class + op-range condition and remove nothing (elementary hand proof); the odd-y body already uses the unrestricted form; hence both bodies of the general-y conjecture share the literally identical pin rule (d+3Y)≡0 (z-odd)/≡2 (z-even) (mod 4), op=(d+3Y)/2 in [Y+1,2Y], R=z+op; machine confirmation: y=26 unified-form body box1 20,475 + box2 33,432 engine pts bad 0 + 323-pt boundary scan agree; K3490's body_difference_note superseded (cosmetic asymmetry)"
relations:
- type: refines
  target: K3490
  note: 一般y予想のbody_difference_note (pin非対称を証明障害とする記述) を置き換え。pin規則は両ボディで同一形、証明戦略のpinケースは1つに減る
- type: extends
  target: K3489
  note: y=26 fit のボディで機械確認 (制限削除版がbox1/box2でbad 0)
- type: related
  target: K1257
  note: 制限の由来は published cand22 (Y=22)。Y=22 偶数でも同じ議論でvacuous
artifacts:
- path: research/experiments/vertical-fiber-two-token-unified-pin-lemma-20261226/report.md
  role: proof
  note: 手証明の全文・機械確認表・意義 (K3490証明戦略の簡略化) の正本記録
- path: research/experiments/vertical-fiber-two-token-unified-pin-lemma-20261226/unified_pin_check.js
  role: verifier
  note: 統一形ボディ (制限削除) のnode移植版確認電池。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-unified-pin-lemma-20261226/output/audit.json
  role: data
  note: 手証明の構造化記録と機械確認実測値 (box1 20,475点・box2 33,432点・境界走査323点)
- path: research/log/2026-12-26-unified-pin-lemma.md
  role: log
  note: 発見・証明・出版の実行記録
scope: >-
  2トークン残余ゲームのパラメトリック2ボディ (一般y予想K3490) のpin規則に関する補題。
  偶数Yにおいてpublished偶数y系ボディのpin d範囲制限は (mod-4クラス+op範囲) から
  自動的に導かれ何も除去しない (vacuous)、したがって両ボディのpin規則は
  (d+3Y)≡0 (z奇)/≡2 (z偶) (mod 4)、op∈[Y+1,2Y]、R=z+op の同一形に統一される、
  という命題。初等的mod-4算術による手証明で確定 (proved)。y=26での機械確認
  (統一形ボディのbox1/box2全走査 bad 0) を伴う。K3490の証明戦略を簡略化する。
evidence: >-
  手証明 (全偶数Y): z奇クラス d≡Y (mod 4)、op範囲から d∈[-Y+2,Y]。d=-Y+2 の
  クラス所属条件 2Y≡2 (mod 4) はY奇数と同値で、偶数Yでは不成立 → 範囲内クラス要素は
  -Y+4開始。上端 d=Y はクラス所属、d=Y+4 は op=2Y+2>2Y で範囲外。よって pin⊆[-Y+4,Y]。
  z偶クラス d≡Y+2 (mod 4)。d=-Y+2 の所属条件 -2Y≡0 (mod 4) はY偶数で成立するが、
  制限は d≥-Y+2 (等号込み) で許容。上端は d=Y がクラス外 (2差)、最大クラス要素は
  Y-2、d=Y+2 は op=2Y+1>2Y。よって pin⊆[-Y+2,Y-2]。両制限ともvacuous。
  奇数Yでは奇数y系ボディがもともと無制限形を使用。機械確認 (TSサンドボックス、
  y=26偶数y系ボディから2つのd範囲制限を削除した統一形): box1 (z=0..14, x=26..40,
  R≤x+z+50) 20,475点 bad 0、box2 (z=15..30, x=26..46, R≤x+z+40) 33,432点 bad 0、
  境界行ターゲット走査323点は両形で一致 (Y=26ではこれらの行はクラス外の非pin行と
  いう予測どおり、非決定的な証拠と正直記録)。決定的証拠は手証明+box全走査。
---

# 統一pin規則補題 (proved)

## 主張

一般y予想 (K3490) の2ボディのpin規則は、すべてのYで次の**同一形**に書ける:

- z奇: (d+3Y) ≡ 0 (mod 4)、op = (d+3Y)/2 ∈ [Y+1, 2Y]、R = z+op
- z偶: (d+3Y) ≡ 2 (mod 4)、op = (d+3Y)/2 ∈ [Y+1, 2Y]、R = z+op

published 偶数y系ボディ (cand22系統) の明示的 d 範囲制限
(z奇 d∈[-Y+4,Y]、z偶 d∈[-Y+2,Y-2]) は偶数Yではこの条件から自動的に導かれ、
何も除去しない (vacuous)。

## 証明

frontmatter の evidence に全文。要点: d=-Y+2 の z奇クラス所属条件 2Y≡2 (mod 4) は
Y奇数と同値 (偶数Yで不成立)、z偶の上端はクラス構造から自動的に Y-2、いずれも
mod-4 算術の初等的帰結。

## 意義

K3490 の body_difference_note は置き換えられる (非対称は見かけ)。一般y予想の
証明戦略における pin ケースの場合分けが1つに減る。

## 限界

T側pin規則のみ。band/tail の偶奇構造は published のまま。機械確認は TS サンドボックスのみ。
