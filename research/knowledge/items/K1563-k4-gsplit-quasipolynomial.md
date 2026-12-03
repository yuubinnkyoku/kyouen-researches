---
id: K1563
title: "k=4 部分集合軌道の PSL/PGL 分裂数 G_split(4,q) の準多項式閉形式（周期24・8類表、Jacobi/指標和による全称導出）・char 3 では merged 軌道と generic 軌道の両方が分裂に寄与・N_4^PSL 閉形式・素数上の厳密周期24の即時確定"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k4-subsets, character-sums, quasi-polynomial, cross-ratio]
aliases: [w88, k4-gsplit-quasipolynomial, renumbered-from-K1561]
relations:
  - type: extends
    target: K1538
    note: "K1538 は k=4 の PGL 側閉形式と per-orbit 分裂判定（harmonic ⟺ q≡1 mod 8、equianharmonic 常に分裂、generic ⟺ χ(−λ)=χ(λ−1)=+1）を出版し、G_split(4,q) の閉形式を open として明示していた。本項はその open を閉じる: G_split = (q+c_r)/24（r = q mod 24、c = {1:23, 5:−5, 7:17, 11:−11, 13:11, 17:7, 19:5, 23:1}）、char 3 は (q−3+18[f偶])/24、偶q は 0。導出は Jacobi 和 Σχ(x(x+1)) = −1 と N(a,b) = (q−2−aχ(−1)−b−ab)/4 の指標和計算で、per-orbit 判定は K1538 と同一の安定化群構造（generic V_4・harmonic D_4・equi A_4・char3 S_4）に立脚する。"
  - type: depends_on
    target: K1543
    note: "定理1（PGL軌道が2つのPSL軌道に分裂 ⟺ Stab_{PGL}(S) ⊆ PSL）が本項の全分裂判定の基盤。"
  - type: verifies
    target: K1541
    note: "本項の閉形式と K1541 の Burnside 級数 NPGLbig の k=4 値を全素数冪 q ≤ 10⁶（78,734体）で三方一致検査（sweep）。この相互検証が実装バグ2件（q³ > 2⁵³ の浮動小数点崩壊・φ(4)=6 バグ）を検出した。"
  - type: verifies
    target: K1542
    note: "同上の NPSLbig 側（+G_split の Burnside 級数全称化の k=4 インスタンス）。census（q ≤ 31 の全要素掃引）と anharmonic 独立経路（3,930体）でも一致。"
  - type: related
    target: K1560
    note: "k=8/9 の Burnside 閉形式（K1560）との対比。k=4 では (a) 安定化群分類が cross-ratio の S_4 → S_3 構造から閉じ、(b) 指標和だけで G_split が準多項式に崩壊し、(c) 8類の c が相異なることから素数上の厳密周期24が即時に確定する。K1560 §4 で未解決として残した k=8/9 の周期最小性への本手法（類別定数表の相異なり性による議論）の適用は次候補。"
  - type: related
    target: K1561
    note: "番号衝突の解消: 同一時刻に並走した高速レーン実行（双方が w88）が互いを知らないまま同じ K1561 を取得した（t1-collapse-elementary が 06:13:49Z、本項は 06:15:31Z に main 到達）。AGENTS.md の先着規約により本項が K1561 から K1563 に再採番された（w89 実行が整理・旧 K1561-k4-gsplit-quasipolynomial.md は削除済み）。内容への依存なし。"
artifacts:
  - path: research/experiments/w88-k4-gsplit-20261203/proof.md
    role: proof
    note: "§0 設定（cross-ratio パラメトライズ・|Stab| = 4·|Stab_{S_3}(λ)| の証明・型別安定化群 V_4/D_4/A_4/S_4）・§1 型別分裂判定の全証明（generic: V_4 生成元の det = −λ, λ−1 による χ 条件と軌道不変性、harmonic: D_4 ⊆ PSL ⟺ q≡1(8)、equi: A_4 ⊆ PSL の mod 12 場合分け証明、char3: S_4 ⊆ PSL ⟺ f偶）・§2 指標和補題（Jacobi 和 = −1 の初等証明・N(a,b) 公式）・§3 組立（8類表で全類の手計算展開）・§4 char 3（merged + generic 分解、census q=27 での発見を含む構造修正）・§5 偶q・§6 N_4^PSL 閉形式・§7 周期最小性・§8 検証5系統・§9 限界。"
  - path: research/experiments/w88-k4-gsplit-20261203/README.md
    role: summary
    note: "実行記録（結果表・検証5系統表・実装教訓7件〔JS負数剰余・q³ > 2⁵³ 浮動小数点・φ(4)・GF実装バグ3連発・逆元漰回式の整数除算・char 2 でχ不存在・char 3 の harmonic/equi 合流〕・限界開示・次候補）。"
  - path: research/experiments/w88-k4-gsplit-20261203/w88.js
    role: verifier
    note: "k=4 検証器（Node.js 単一ファイル・依存なし）。7モード: sweep（全素数冪で Burnside 級数〔BigInt〕と閉形式の三方一致）、census（小q 16体の PGL 全要素列挙 + 4-subset 軌道 BFS + per-orbit 安定化群・分裂判定照合）、anh（anharmonic 軌道分解 + 特殊軌道の24置換明示安定化群 det 検査という独立第3経路、3,930体）、chars（N(a,b)・Jacobi 和 brute 検証）、fits（周期最小性の反例ペア・char3/偶q 行）、values、self。GF(p^f) は Rabin 既約判定 + log/exp 表 + 分配法則サンプル検査つき。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_sweep.txt
    role: output
    note: "sweep q ≤ 10⁶: 78,734体・不一致0・787ms。代表値表つき。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_census.txt
    role: output
    note: "census 16体。型別安定化群サイズ {G:4, H:8, E:12, M:24, C:12} と分裂数が理論と完全一致。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_anh.txt
    role: output
    note: "anharmonic 独立経路: 3,930体全 assert 通過・47.5s。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_chars.txt
    role: output
    note: "指標和補題の brute 検証: 184体。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_fits.txt
    role: output
    note: "周期最小性（各 T | 24, T<24 への反例素数ペア明示）・char3 行 f≤12・偶q 行19体・整数性78,734体。"
  - path: research/experiments/w88-k4-gsplit-20261203/outputs/w88_values.txt
    role: output
    note: "代表値表（q ≤ 923,521 の40体、N_PGL/G_split/N_PSL）。"
---

# K1563: G_split(4,q) の準多項式閉形式

## 命題（全素数冪 q で成立）

PGL(2,q)・PSL(2,q) の P^1(F_q) 4点部分集合への作用に対して
G_split(4,q) := N_4^PSL(q) − N_4^PGL(q)（PGL軌道のうちPSLで2分裂する個数）は:

- **奇q, char ≠ 3**: G_split(4,q) = (q + c_r)/24、r = q mod 24、
  c = {1:23, 5:−5, 7:17, 11:−11, 13:11, 17:7, 19:5, 23:1}。
- **char 3**: G_split(4,3^f) = (q − 3 + 18·[f偶])/24。
  構造分解: merged 軌道（λ=−1、安定化群 S_4、[f偶] で分裂）+
  generic 軌道（χ(−λ)=χ(λ−1)=+1 で分裂、個数 (q−9+18[f偶])/24）。
- **偶q**: G_split = 0（PSL = PGL）。
- **系**: N_4^PSL = N_4^PGL + G_split により
  奇q char≠3: N_4^PSL = (5q + 16e + 4 + c_r)/24（e = [3|q−1]）、
  char 3: N_4^PSL = (5q + 9 + 18[f偶])/24。
- **系（周期最小性）**: c の8値が相異なるため、素数上の準多項式としての
  厳密周期はちょうど24。

## 対象範囲

すべての素数冪 q（奇q は8剰余類、char 3 は f の偶奇、偶q は PSL=PGL）。
証明は全称（proof.md §1〜§7）。

## 現在の根拠

- 証明: proof.md。基盤は K1543 定理1（Stab ⊆ PSL ⟺ 2分裂）と
  cross-ratio の S_4 → S_3 構造（|Stab_{PGL}| = 4·|Stab_{anharmonic}(λ)|）。
  分裂判定は型別に安定化群の明示生成元の det 計算で証明
  （generic: V_4 生成元 z↦λ/z（det −λ）・z↦(z−λ)/(z−1)（det λ−1）、
  harmonic: D_4 の V_4 部分は χ(−2)、4回転 (z−1)/(z+1) は det 2 ⟹ q≡1(8)、
  equi: A_4 ⊆ PSL の mod 12 場合分け、char3: S_4 ⊆ PSL ⟺ χ(−1)=+1 ⟺ f偶）。
  計数は Jacobi 和 Σχ(x(x+1)) = −1（初等証明つき）と
  N(a,b) = (q−2−aχ(−1)−b−ab)/4 の指標和で閉じ、8類展開は手計算検証済み。
- 機械検証5系統（sweep 78,734体・census 16体・anharmonic 3,930体・
  chars 184体・fits）すべて ALL OK。相互検証の過程で実装バグ3件
  （q³ > 2⁵³ 浮動小数点・φ(4)・GF 逆数表）を検出・修正。

## 限界

- k ≥ 5 への直接一般化は範囲外（安定化群構造が k で非自明に増える）。
- char 3 の構造分解（merged + generic の両方が寄与）は本項の新規修正であり、
  K1538 当時の「S_4 subfield 補題で 18 を説明」という帰属は不完全だった
  （census q=27 で generic 軌道の分裂を実測して確定）。
- 素数上の周期最小性は「c が p mod T の関数ではありえない」ことによる
  準多項式（分母24・次数0類別定数）の意味での主張である。
