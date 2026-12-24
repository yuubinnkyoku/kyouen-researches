# Claim: DIVISOR-ORBIT-ZEROSUM 定理・ATOM-ORBIT 予想（K3204）— 1630z 2026-12-24

Status: CLOSED（K3204 として出版。キット:
research/experiments/oddq-divisor-orbits-1630z-20261224/、
log: research/log/log-2026-12-24-oddq-divisor-orbits-1630z.md）

高速レーン 1630z セッション（継続セッション・~17:25Z 再開）。
前半（1630z オリジナル）は q=83 stack4 抽出に成功し
5 予想的中・DIVISOR-ORBIT-ZEROSUM 定理の証明に至ったが、
**~17:18Z の sandbox reset（Koyeb 503）で未出版の成果
（scripts 8 本・outputs・q=83 アーティファクト）を喪失**。
Knowledge（kyouen-research）に記録済みの数値は正確に引き継ぎ、
本セッションは定理の独立数値検証（小 q・直接 model 構築）と
K3204 出版を実施した。q=83 再抽出（K3203）は次回実行へ。

**DIVISOR-ORBIT-ZEROSUM 定理（K3204・proved、全奇素数 q 全称）**:

- 類円 Z_ncls (ncls = q+1 = 2h) のペア対合 c ↦ d−c を
  Z/M (M は ncls の真因数) に巻き上げた対合 a ↦ d−a の軌道が
  ペア集合をブロック B_[r] = {P : rep(P) mod M ∈ {r, d−r}} に分割し、
  **各ブロックで tP 零和 Σ tP ≡ 0 (mod q)**。
- 証明 = K3099 Lemma MU（T(c) = Tr(m2·ζ^c)/2 のファイバー = 類ペア・
  proved）+ tP 規約（tP(pair(c)) = −T(c+h) = T(c)・ζ^h = −1）+
  等比級数（Σ_{c ≡ r mod M} ζ^c = 0・ζ^M ≠ 1 は M < ncls と同値）。
  K3199 SECTOR-ZEROSUM（proved・M=3）の全真因数への一般化で、
  **3|h を仮定しない**（q ≢ 5 mod 6 でも ncls の真因数すべてで成立）。
- **逆の経験的成立 (DO3・computed)**: 全 M ∈ 1..ncls をスイープすると
  「全ブロック零和」は真因数 M ちょうどで成立し、M = ncls や
  M ∤ ncls では必ず非零ブロックが現れる（テスト全素数で無例外）。
  真因数性は成立条件として sharp（有限観測）。

**系: s-ブロック公式（proved）**: s(pair(c)) = pair(c+h)（K3177・
proved）より、任意の M で s: B_[a] ↦ B_[a+h mod M]。M=6・q ≡ 5 mod 6
では h ≡ 0 or 3 (mod 6) によりブロック上恒等または 1 不動 + 1 交換。
q=11,83 の s 恒等・q=17,41 の 1 固定 + 1 交換・q=59 のブロック内
原子交換 ((5,4,3,2,1,0)) の全観測を説明。

**ATOM-ORBIT 予想（K3204・conjectured、5/5）**:

- 影例外 (dim ker2 B = 2k > 0 ⇒ q ≡ 5 mod 6 ⇒ 6 | ncls 真因数) の
  E3K 正準原子は M=6 ブロック（3 個・サイズ h/3）を細分する:
  k=1 は原子 = ブロック、k=2 は各ブロック = 原子 2 個の和。
- 本セッションの再検証 (MO3-MO5): 1550z キットの atoms_all.json
  (q=11,17,41,59) と新抽出（0400z コアキット直接構築・q=11,17,41）の
  d・ペア代表集合・tP 全件一致を確認した上で、
  q=11,17,41: 原子 = M=6 ブロック (k=1)・s-ブロック公式一致。
  q=59 (atoms_all.json データソース・直接構築は重いため):
  各原子は単一ブロックに包含・2:1 細分・s はブロック内交換。
- q=83 (k=1): 1630z 前半の stack4 抽出で原子 = mod-6 ブロック
  ({0,5},{1,4},{2,3} 型) を実測済みだがアーティファクト喪失。
  再抽出は次回（K3203）。
- k=1 で ATOM-ORBIT を仮定すると E3K-S (1) セクター純度・
  (2) トリプル 1S+2M（K3199・conjectured）が機械的に従う。

**数値検証（本キット・0400z コアキット依存の直接 model 構築）**:
DO0-DO3 を q = 3,5,7,11,13,17,19,23,29,31,37,41,43 で、
MO1-MO5 を同素数 + atoms_all.json で実施（q=59 は atoms_all.json
フォールバック）。MO6 で M=3 ブロックが 1550z SZ4 の r・サイズ・
零和を再現。結果は
divisor_orbits_summary.json・mod6_orbits.json 参照
（すべて converse OK・定理予測と一致・ATOM-ORBIT 5/5 中 4 例を
独立再検証、q=83 は実測記録のみ）。

**1630z 前半の成果（アーティファクト喪失・Knowledge 記録から）**:
q=83 stack4 抽出 456s・peak 634MB。dim ker B(E_83) = 2
（5 番目の影例外・mod-24 最初の陽性予測 83 ≡ 11 mod 24 的中）。
detE = 2^43·1075033²・detC = 2150066² = (2·251·4283)² 完全平方・
h=42・d=59・SNF(C_83) = [1^39, 2150066, 2150066]・
SNF(M'_83) = [1^40, 2150066, 2150066]・e2=[1,1]。
E3K k=1（原子 = mod-6 ブロック・[M,S,M]・s 恒等）・CR3-K・
SECTOR-IND・TAU-SPLIT・CR3 等式の 5 予想全部的中。
q=83 全真因数 M ∈ {1,2,3,4,6,7,12,14,21,28,42} のブロック零和
ALL PASS 実測済み（喪失・再検証待ち）。
これらの確定（K3203 出版）は次回実行が stack4 再 build から行う。

**q=83 軽量再検証（本セッション追記・出版アーティファクトで確定）**:
d = Klog(τ²) mod ncls と tP は GF(q^4) 演算のみで計算できる
（幾何不要・cprime_data と同一公式）ことを利用し、
GF4Lite3(83) 単一インスタンス（113.6s・~400MB）で再計算。
**d=59・全真因数 M ∈ {1,2,3,4,6,7,12,14,21,28,42} PASS・
converse OK・M=6 ブロック 3 個（サイズ 14・零和）が 1630z 記録の
E3K 原子 B1/B2/B3 と完全一致**（B1={0,5,6,11,12,17,18,23,24,
29,60,65,66,71} 等）。よって q=83 の divisor-orbit 部分
（DO2/DO3・ATOM-ORBIT データ点）は再検証済み（computed）。
軽量パスの等価は verify_q83_light.py で q=5,11,13,19 の
フル抽出と全件比較し ALL PASS。幾何依存の dim/SNF/E3K
カーネル構造のみ K3203（全再抽出）待ち。

検証: 定理は証明（K3099・K3177 は proved 依存）。DO0-DO3/MO1-MO5
は決定論的有限検証（抽出は 0400z コアキット・原子データは 1550z
キットとの全件突合せ）。ATOM-ORBIT は conjectured のまま。
