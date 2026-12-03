---
id: K1545
title: "PGL(2,q) の P¹ 5点部分集合の安定化群の全称完全分類（6 型のみ: T1/C2/C4/S3/D5/F20）+ 型×q mod 8 の per-orbit 分裂則 + 型別軌道数の全称閉形式（定理E: C2 = (q−3)/4 − [3|q−1] − [5|q²−1] − [char5]/2 − C4/2・C4 = [4|q−1][char≠5]・T1 = N₅^PGL − (q−3)/4 − …）"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w72, k5-stabilizer-classification, k5-split-table]
relations:
  - {type: extends, target: K1543, note: "K1543 が open として残した『k-subset に現れる安定化群型の完全な発生分類』の k=5 での解決。定理1（分裂 ⟺ Stab ⊆ PSL）と補題B/C/D（要素別所属則）の上に、補題2′（odd k の要素目録: 偶数位数元は split semisimple で位数 2/4 のみ・unipotent は位数 5 の 5+0 型のみ）、Borel の巡回 Sylow-2、normalizer lifting（C3→S3・C5→D5 への強制拡大）を重ねて安定化群を 6 型に確定し、型ごとの分裂条件と軌道数を決定した。"}
  - {type: related, target: K1541, note: "軌道数 N_k^PGL の閉形式の per-orbit 側の解剖。型別軌道数（定理C）は N_5^PGL の非自明寄与の構造説明を与え、C2 型軌道数の閉形式が残課題。"}
  - {type: related, target: K1538, note: "k=4 の harmonic/equianharmonic 類分類に対応する k=5 の安定化群分類。k=4 で現れた S₄ 型（char 3 の q=9）や A₄ 型は k=5 では出現しない（位数 6 元の不可と Borel Sylow-2 による除外）。"}
artifacts:
  - {path: research/experiments/w72-k5-stabilizer-classification-20261202/proof.md, role: proof, note: "定理A（6 型分類）・定理B（分裂則: C2/S3/D5 ⟺ q≡1 mod 4、C4/F20 ⟺ q≡1 mod 8）・定理C（S3/D5 は各フレーバー 1 軌道・char5 unipotent pentad は常に F20）・定理D（発生必要条件）・補題1–3（faithful action・要素目録・Borel 巡回 Sylow-2）の全称証明。"}
  - {path: research/experiments/w72-k5-stabilizer-classification-20261202/classify.js, role: verifier, note: "w71.js の全 5 軌道出力（q=5..49 legs）から安定化群型を要素目録プロファイル+fp 集計で機械推定し、(A) 型が 6 型リスト内 (B) 定理B の分裂予測と観測の一致 (C) 発生必要条件 (D) fp 集計による補題2′ 整合を照合。q=5..31 の 61 軌道で FAIL 0（37/41/49 脚は legs 完了後に追記）。"}
  - {path: research/experiments/w72-k5-stabilizer-classification-20261202/README.md, role: output, note: "w71 未実施延長脚（q=25..49・全 ALL OK）の実行記録と型別 census 表。"}
---

## 命題・範囲

q を奇素数冪、S ⊂ P¹(F_q)、|S| = 5、5 ≤ q−2。

1. **定理A（分類）**: Stab_PGL(S) は T1, C2（2+2+1）, C4（4+1・4|q−1）,
   S3（3+2・3|q−1）, D5（pentad・5|q²−1）, F20（char 5・素体 F₅ アフィン
   pentad）の 6 型のいずれかに同型。C3/C5 は normalizer lifting で必ず
   S3/D5 に拡大、V₄/D₄/A₄/S₄/A₅ は点固定なら Borel の Sylow-2 が巡回
   であることと矛盾（A₅ は transitive のみで点安定化群 A₄ ⊂ Borel が矛盾）、
   S₅/C₆/D₆ は位数 6 元が odd set を安定化できないこと（補題2′）で不可。
2. **定理B（分裂則）**: T1 は常に分裂、C2/S3/D5 は ⟺ q ≡ 1 (mod 4)、
   C4/F20 は ⟺ q ≡ 1 (mod 8)。偶数位数元の所属則（位数2: 4|q−1、
   位数4: 8|q−1）から直ちに出る。
3. **定理C（軌道数）**: S3 型は 3|q−1 のときちょうど 1 軌道、D5 型は
   split（5|q−1）/nonsplit（5|q+1）各フレーバーちょうど 1 軌道
   （fp 集計で機械判別・両フレーバーの観測あり）。char 5 の unipotent
   pentad は x ↦ ax + c（a ∈ F₅^×）で安定化され常に F20 型。
3a. **定理E（型別軌道数の全称閉形式）**:
   S3 = [3|q−1]・D5 = [5|q−1]+[5|q+1]・F20 = [char5]（全 F20 集合は
   素体 F₅ の加法 coset pentad・軌道 1 本）・C4 = [4|q−1][char≠5]
   （char 5 では位数 4 部分群 ⟨λ⟩ = F₅^× で 4+1 型集合が F20 pentad に
   飲み込まれ C4 軌道は消える）・
   C2 = (q−3)/4 − [3|q−1] − [5|q−1] − [5|q+1] − [char5]/2 − C4/2
   （対合入射数 I = q(q+1)(q−1)(q−3)/8 から S3/D5/F20/C4 の対合
  占有率を差し引く）・T1 = N₅^PGL(q) − (q−3)/4 − [char5]/2 − C4/2。
   N₅^PGL の完全な型解剖であり、G_split(5,q) の構成的別証明を与える。
4. **補題2′（odd k 要素目録）**: S を固定する偶数位数元は split semisimple
   で位数 2（2+2+1）または 4（4+1）、unipotent は位数 5（char 5、5+0）のみ。

## 現在の根拠と限界

- proof.md に全称証明（有限計算には依存しない）。
- 有限機械検証: classify.js が w71.js の k=5 全 119 軌道（q = 5..49 全 15 体、
  2026-12-02 完了）を型推定し、定理A の型リスト外 0・定理B の分裂予測の
  不一致 0・必要条件違反 0・fp 集計違反 0・定理E 閉形式との不一致 0。
- w71 の未実施だった延長脚 q ∈ {25,27,29,31}（+ q ≤ 23 再取得）と
  q ∈ {37,41,49} を実行し全 legs ALL OK。q = 41（20 | q−1、q ≡ 1 mod 8）で
  F20 型は出現せず C4 のみ — Dickson 部分群分類による char≠5 の F20
  非出現の判定実験として PASS、F20 = [char5] を補強。q = 49 は p = 7 の
  素数平方体で C4 = [4|q−1][char≠5] = 1 が実際に出現。
- q ≥ 32 の legs は、w71.js の安定化群スキャンが 32 ビットビットマスク
  （`1<<x`、JS のビット演算は 32bit 打ち切り）を使っていて N = q+1 > 32 で
  破綻するバグを flag 配列に置換修正してから再実行したもの
  （修正版 w71.js を実験 dir に同梱。q ≤ 31 の既存 legs は N ≤ 32 で
  影響なし。classify.js にはバグなし）。
- 未解決: k = 6（偶数集合: nonsplit 対合 2+2+2、位数 6 元、unipotent
  1+3a 型）への拡張、q = 5^f（f ≥ 3）での F20 軌道数の直接 census。
  C2 型軌道数は定理E で閉形式解決済み。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。
