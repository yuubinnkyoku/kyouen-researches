---
id: K1543
title: "PGL(2,q) の P¹ k-部分集合軌道の per-orbit PSL 分裂判定: det-類準同型による要素別普遍則（奇数位数元は常に PSL・split/nonsplit 半単純元は 2·ord | q∓1・対合は不動点数で二分）+ subfield 補題（f 偶で PGL(2,q₀) ⊆ PSL(2,q)）+ 奇数 k の強制型系（K1542 が open として残した k ≥ 5 の『どの軌道が割れるか』を解消）"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w71, per-orbit-psl-split, det-class-laws, subfield-lemma]
relations:
  - {type: extends, target: K1542, note: "K1542 は分裂数 G_split(k,q) を閉形式で与えたが『どの軌道が割れるか』は open と明示。定理1（分裂 ⟺ Stab ⊆ PSL）+ 定理2（要素別判定: unipotent/奇数位数は常に PSL・split は 2n | q−1・nonsplit は 2n | q+1）+ 定理3（subfield 補題 q = q₀^f: f 偶なら PGL(2,q₀) ⊆ PSL(2,q)、f 奇なら交わり = PSL(2,q₀)）+ 系1（奇数 k は偶数位数 stab 元がすべて split 型に強制・q ≡ 3 mod 4 では |Stab| 奇 ⟺ 分裂）+ 系2（k ≥ 5 の自明 stab 軌道は常に分裂）で per-orbit に決定可能にした。"}
  - {type: related, target: K1538, note: "定理1 は K1538 の index-2 補題の再定式化。要素別法則は k=4 で P4 の per-class 判定を再現し（equianharmonic 常に分裂の別証明・harmonic q ≡ 1 mod 8・char-3 S₄ 類の q=9 分裂は subfield 補題で説明）、k=3 で 2 軌道則 ⟺ χ(−1)=1 を再現する。"}
  - {type: related, target: K1541, note: "軌道数の照合先（PGL 側閉形式）。w71 の正準形直接計算は Burnside と独立な第3系。"}
artifacts:
  - {path: research/experiments/w71-per-orbit-psl-split-20261202/proof.md, role: proof, note: "定理1–3・補題A–D・系1–2 の全称証明（det-類準同型・F_{q²} 生成元による nonsplit 解析・二重剰余類による軌道数・subfield の平方類計算）。"}
  - {path: research/experiments/w71-per-orbit-psl-split-20261202/w71.js, role: verifier, note: "正準形による軌道分解 + per-orbit stab 掃引 + 要素別法則検査（oddlaw/involaw/typelaw）+ K1541/K1542/GsplitCF 閉形式照合 + PSL 生成元閉包（e>1 は原始元並進追加）+ q ≤ 17 の PSL-only per-orbit BFS。本セッションは q ∈ {4,5,7,8,9,11,13,16,17,19,23} × k ∈ {3..8} で 63 検査 ALL OK・FAIL 0。q=25..49 脚は計算環境障害で未実施（README に再実行コマンド）。"}
  - {path: research/experiments/w71-per-orbit-psl-split-20261202/README.md, role: output, note: "検証表・観測された非自明軌道（q=9 の S₄⊂A₆ 分裂・q=7 equianharmonic A₄ 分裂・q=5 F₂₀/PGL(2,5) 非分裂など）・未実施脚の再実行コマンド。"}
---

## 命題・範囲

q を素数冪、G = PGL(2,q)、H = PSL(2,q)、S ⊂ P¹(F_q)、|S| = k。

1. **定理1**: S の G-軌道が H でちょうど 2 軌道に割れる ⟺ Stab_G(S) ⊆ H。
2. **補題B（普遍）**: ord(g) 奇数 ⇒ g ∈ H（q 偶も含め自明）。
3. **補題C/D（普遍・q 奇）**: g の H 所属は
   unipotent ⇒ 常に / 半単純 split 位数 n ⇒ n 奇数または 2n | q−1 /
   半単純 nonsplit 位数 n ⇒ n 奇数または 2n | q+1。
   対合は split 型（不動点 2・H ∈ ⟺ q ≡ 1 mod 4）と nonsplit 型
   （不動点 0・H ∈ ⟺ q ≡ 3 mod 4）に二分。
4. **定理3（subfield 補題・普遍）**: q = q₀^f、q₀ 奇。
   f 偶 ⇒ PGL(2,q₀) ⊆ PSL(2,q)（S₄ ⊂ A₆ 型）。f 奇 ⇒ PGL(2,q₀) ∩ PSL(2,q) = PSL(2,q₀)。
5. **系1（奇数 k）**: Stab の偶数位数元はすべて split 型。
   q ≡ 3 (mod 4) では 軌道分裂 ⟺ |Stab| 奇数。
6. **系2（k ≥ 5）**: 自明安定化群の軌道は常に分裂。

## 現在の根拠と限界

- proof.md に全称証明（補題A–D・定理1–3・系1–2）。
- 有限機械検証: q ≤ 23 の全軌道（k=3..8）で
  軌道数・分裂数が K1541/K1542 閉形式と一致、per-orbit 軌道-安定化群・
  |stab∩PSL| ∈ {|stab|, |stab|/2}・要素別法則（stab 全要素）・
  PSL-only BFS（q ≤ 17）・生成元閉包位数がすべて ALL OK（63 検査）。
- 未実施: q ∈ {25..49} 脚（計算環境障害・README に 1 行再実行コマンド）、
  k-subset に現れる安定化群型の完全な発生分類表（q ≤ 23 で観測、
  全称発生分類は有限部分群分類からの更なる導出が残る）。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。
