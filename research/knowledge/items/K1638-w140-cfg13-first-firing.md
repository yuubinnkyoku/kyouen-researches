---
id: K1638
title: CFG13 欠落 conflict の初発火 13 行を全部測定 — K1635 修正は 13/13 で必要・12/13 で十分クリーン、f=96 (k=193) は修正後も refined form に 4 違反 + 6 killer-struct 失敗が残存（m=2^6, sigma=1, d=2^5 円筒・k≡1 mod 2^6）で「必要だが不十分」の初の部分反例・v2(f)=5 残存機構の反証可能予測 (a)-(d) を登録
kind: proposition
date: 2026-12-04
experiment: research/experiments/w140-cfg13-first-firing-20261204/
relations:
  extends: [K1635]
  verifies: [K1632]
status: computed
---

## 主張

w140 が K1635 の CFG conflicts 欠落 13 件（f→p=2f+1）の**初発火行 k=p をすべて**
公表ハーネス（unpatched・w132-repaired.js blob 0b6f04a3）と修正ハーネス
（patched・conflicts に p を追加・w140patch.js が機械生成）の両方で測定した
（13×2 行・決定性・f=90 の patched は公表 w137-d90-patched.js と byte-identical
〔FNV-1a 4e813aaa・len 67,839〕）。

1. **必要性は 13/13 で全称（機械検証）**: 全行で unpatched は refined form と
   witness の両方に違反を出し、違反 witness はすべて欠落素数 p を含む
   （form 違反 8..96・witness 違反 24..96・p を含む witness 24..96・
   f=90 は w137 の 8/60 を再現）。署名は 13 行で同一。
2. **十分性は 12/13**: f=63,65,69,74,75,78,81,83,86,89,90,95 では patched は
   全検査（form/witness/predicate/W/blocking/construction/monotonicity/
   killer-structure）違反ゼロ・collisions が C_p 死を p:N（N=unpatched witness
   違反数）で帰属・**realized/dead は unpatched と全行同一**（conflict 集合は
   帰属のみを変え真値を変えない・13/13 で確認）。
3. **f=96 (k=193) は部分反例（新発見）**: patched で witness はクリーン
   （193:52・許容集合拡張）・D96 predicate は 156/156 OK だが
   **refined form に 4 違反が残存**
   （パターン 111111111010010/1002/11002/1010・truth=true で flag・tw2・
   全 block 項・tw193c すべて false）し **6 件の KILLER-STRUCT-FAIL** が発生
   （上記 4 + 111111111010000/11000・すべて m=64=2^6, sigma=1・
   d=2^5=32 円筒・k=193 ≡ 1 mod 2^6・ソースは 2-slack だが tw2 窓条件不発火）。
   **K1635 の完全 conflict 集合は必要だが f=96 の refined form には不十分**。
   C_193 初発火と同時に d=2^v2(f) 円筒の残存 killer 機構が発火する。
   クリーンだった 12 件はすべて v2(f) ≤ 1（f=96 のみ v2=5）。
4. **反証可能な予測を登録**: (a) f=224=2^5·7（2f+1=449 素数）の k=449 で
   同種 m=64, sigma=1 残存クラス出現。(b) f=96 の k=386=2·193（C_193 第2発火）
   でも再発火。(c) f=288=2^5·3^2（2f+1=577 素数）の k=577 も m=64 クラスを継承。
   (d) v2(f) ≤ 4 の行では残存クラス不出現（今回の v2≤1 の 12 クリーンが部分裏付け）。
   これらは次回測定で検証されるまで全称主張しない。

## K1635 からの状態更新

- K1635 の修正則（完全 conflict 集合）は初発火 13 行すべてで**必要**と確定
  （単一実例から全 13 実例へ拡張）。
- 十分性に例外が存在: f=96（k=193）。k>107 の f=63..96 測定では修正リストに
  加えて f=96 系（v2(f)=5・k≡1 mod 2^6 行）の残存機構に注意。
- k ≤ 107 の公表結果は引き続き無影響（初発火は k=p ≥ 127）。

## エピステミック状態

- 測定は単一行 k=p の有限完全列挙（d-mode ハーネス・決定性・両側）。
  必要性 13/13 と十分性 12/13 はこの 13 行に関する有限全称（機械検証済み）。
- f=96 残存機構の v2 依存一般則は予測段階（(a)〜(d) で検証予定）。
- 11×11 空盤・19 roots・二石 root・第三手・全 closure class は全時点 UNKNOWN・
  verdict 不消費・WIN 行の裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。
