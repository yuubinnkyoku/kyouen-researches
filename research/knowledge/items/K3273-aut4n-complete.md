---
id: K3273-aut4n-complete
kind: theorem-package
status: proved
topics: code, product-code, grid, automorphism-group, affine-group, reed-muller, leak, cyclic-code, full-cycle, ekR, johnson-graph, kernel-enumeration, element-order, parity-dichotomy
aliases: [Aut E_4 x E_n complete determination, THM-AUT4N-ODD odd n H_n free translation, THM-AUT4N-EVEN even n Aut equals G_n sum g zero, Aut E_4 x E_6 equals 4423680, Aut E_4 x E_7 equals 495452160, Aut E_4 x E_8 equals 3963617280, AUT-M4 conjecture resolved 24*4^(m-1)*m!, COR-NO4N no full 4n-cycle even n, E_4 x E_n not cyclic for all even n >= 6, COR-RATIO leak family ratio even 0 odd 1, minimum class parity dichotomy weight 4 single columns vs weight 8 column pairs, dimension parity dichotomy n+2 odd vs n+1 even, EKR star spine Johnson graph, common linear part necessity, kernel column-wise affine analysis]
relations:
  - type: resolves-open
    target: K3256
    note: "主 open「Aut(E_4×E_6) の完全同定」を解決: Aut = G_n そのもの（下界との差 0）・|Aut(E_4×E_6)| = 4,423,680 = |G_6|。n ≥ 8 側の full Aut との差も 0（|Aut(E_4×E_8)| = |G_8| = 3,963,617,280）。G-NO24 を full Aut・全偶数 n ≥ 6 に拡張（COR-NO4N: full 4n-cycle なし ⟹ 全偶数 n ≥ 6 で cyclic 不可能）。「アフィン性が Aut 超過の必要条件か」にも (4,·) 族で YES の答え（Aut 超過はアフィン leak 群 G_n/H_n のみ）。"
  - type: resolves-open
    target: K3258
    note: "AUT-M4 予想（m 奇 ≥ 3 で |Aut(E_m×E_4)| = 24·4^{m−1}·m!）を転置双対で解決: THM-AUT4N-ODD が |Aut(E_4×E_m)| = 6·4^m·m! = 24·4^{m−1}·m! を全称証明（m=3: 2304 ✓・m=5: 737280 ✓ は K3258 DFS 値と一致・m ≥ 7 は本証明）。leak 家族の (4, 奇 m) 側は閉鎖。残る両側偶非正方（m,n ≥ 6・(6,8) 型）は open のまま。"
  - type: resolves-open
    target: K3260
    note: "open#1「leak 家族 Aut(E_m×E_4) m≥7 と Aut(E_4×E_6) で ratio が 1 を超えるか」を解決: 偶 n ≥ 6 は #full = 0（ratio 0・R(Aut) = ∅・EQUAL-CHAR は空虚充足）・奇 n = 3,5 は ratio 1（単一類・#full = |Aut|/N）。奇 n ≥ 7 の単一類は open のまま（ratio > 1 の可能性は奇 n ≥ 7 にのみ残る）。"
  - type: related
    target: K3221
    note: "(4,6) 基本設定データ（dim 7・128 語・ヒストグラム・最小類 = 列ペア 15 語）を回帰。n ∈ {3,5,7,8} の dim・ヒストグラム・最小類を新規確定値として追加（奇 n は dim n+2・最小類 = 重量 4 単列語 n 個という偶奇二分）。"
  - type: related
    target: K3254
    note: "E_4 = RM(1,2) アフィン性の積側リーク（K3256 の機構）が (4,n) 族全体でちょうど Aut 超過のすべてであることを確定（上界側の初等証明）。n=4 は正方で別扱い（K3254/K3255 領域のまま）。"
  - type: related
    target: K3263
    note: "CYC-OBS の E_4×E_6 非 cyclic（Aut-free・重量枚挙子妨害）を full Aut 決定のルートで独立に再確認（COR-NO4N の n=6 特殊例）。さらに全偶数 n ≥ 6 に拡張し、『m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic』予想の (4, 偶 n ≥ 6) 無限族を全称寄与。"
  - type: related
    target: K3255
    note: "正方側 Aut(E_m×E_m) = (S_m×S_m)⋊C_2（m≠4）との対比で、(4,n) 非正方では Aut = H_n/G_n（S_4×S_n を超えるが (S_4×S_n)⋊C_2 とは異なる拡大・転置対称性なし）という第三の形を確定。"
  - type: related
    target: K3274
    note: "本項目の open_questions「両側偶 m,n ≥ 6 非正方の Aut 分類」を K3274 BOTHEVEN-AUT が解決（Aut = S_m×S_n・非正方分類完成）。m=4 では E_4 = RM(1,2) のアフィン性が列毎並進を吸収して核が巨大化（本項目の G_n/H_n）するのに対し、m ≥ 6 では E_m がアフィンでなく重量 2n クラスの行ペア語が核の対角性を強制する機構の対比。"
  - type: related
    target: K3275
    note: "本項目の open_questions「奇 n ≥ 7 の単一類」を K3275 HNFULL が解決: THM-HN-FULL が H_n の full 4n-cycle を [ord A = 2・τ は n-cycle・(A+I)G ≠ 0] で完全特徴づけし、COR-SINGLE-CLASS が #full(H_n) = 3·(n−1)!·4^n/2 = |H_n|/(4n)（全奇数 n ≥ 3）を全称証明。COR-RATIO の奇数側が全 n で ratio 1 に確定し leak 家族 ratio が完成形（奇 1・偶 ≥ 6 は 0）。"
  - type: related
    target: K3234
    note: "本項目の G_n（leak 族）= thread B K3234（0245z 先行・grid 記法）の V4フリップ族群（Lemma 5(a)・m=4 行）と同一群。|Aut| 公式 6·n!·4^n（n 奇）/ 6·n!·2^(2n−2)（n 偶）が完全一致（(4,5) 737,280・(4,6) 4,423,680・K3297 R4/R5 で照合）。"
  - type: related
    target: K3297
    note: "thread A/B 重複照合の記録（2026-12-25 2030z リナンバー: 旧 K3277-emxen-grid-reconcile・K3277 二重採番の解消）。本項目は K3234 の独立再導出（leak 族の発見経路が異なる: 本項目は核列挙・K3234 は c(x,y) 定義可能性 + V4 分類）。"
  - type: related
    target: K3278
    note: "本項目の Aut 同定の上に新規構造事実を追加: LEM-HN-SIGN（sgn(A,g,tau) = sign(A)^n）により奇 n で H_n∩A_{4n} は指数 2（|·| = 3·4^n·n!）・偶 n ≥ 6 で G_n ≤ A_{4n}（Aut(E_4×E_n) の全要素が偶置換・n=6 で 4,423,680 元）。R(·∩A) = ∅ は 4n 偶の自明性。"
artifacts:
  - research/experiments/aut4n-complete-1825z-20261225/README.md
  - research/experiments/aut4n-complete-1825z-20261225/scripts/verify_aut4n_complete.py
  - research/experiments/aut4n-complete-1825z-20261225/outputs/aut4n_complete_verify.json
  - research/experiments/aut4n-complete-1825z-20261225/outputs/aut4n_complete_verify.log
open_questions: "[2026-12-25 1825z task 3 更新: 奇 n ≥ 7 の単一類は K3275 HNFULL で解決（#full(H_n) = 3·(n−1)!·4^n/2 = |H_n|/(4n) が全奇数 n ≥ 3 で全称証明・EQUAL-CHAR (i)+(ii) が従う）。[2026-12-25 1825z task 2 更新: 両側偶・非正方で m,n ≥ 6 の Aut 完全分類は K3274 BOTHEVEN-AUT で解決（Aut = S_m×S_n・非正方分類が完成）。] n=4（E_4×E_4・正方）は K3255/K3254 領域のまま。E_4×E_n の重量 16 クラス（n=8 の 454 語など）の構造が 11×11 探索の枝刈りに効くか（構造補題の長期レーンへの接続）。"
date: 2026-12-25
session: 2026-12-25 1825z fastlane
---

# AUT4N-COMPLETE: Aut(E_4×E_n) の完全決定（K3256 主 open・K3258 AUT-M4・K3260 open#1 の解決）

## 主張（proved・全称・初等証明＋有限機械アンカー）

1. **THM-AUT4N-ODD**: n ≥ 3 奇なら
   **Aut(E_4×E_n) = H_n = {(A,g,τ)}**（A ∈ GL(2,2)・g: Z_n → F₂²
   は自由・τ ∈ S_n）・**|Aut| = 6·4^n·n! = 24·4^{n−1}·n!**。
2. **THM-AUT4N-EVEN**: n ≥ 6 偶なら
   **Aut(E_4×E_n) = G_n**（K3256 の supergroup・Σg = 0）そのもの・
   **|Aut| = 6·4^{n−1}·n!**。特に
   **|Aut(E_4×E_6)| = 4,423,680 = |G_6|**（下界 = 上界）・
   **|Aut(E_4×E_8)| = 3,963,617,280 = |G_8|**。
3. **COR-NO4N**: n ≥ 6 偶で Aut = G_n は full 4n-cycle を含まない
   ⟹ **E_4×E_n は全偶数 n ≥ 6 で cyclic 不可能**（K3256 G-NO24 の
   full Aut・全 n 拡張）。機構: 列射影 τ は n-cycle 必須・返り写像
   ρ_j = x ↦ A^n x ⊕ h(j) は 4-cycle 必須だが、アフィン 4-cycle は
   線形部の位数 2 を要求し、n 偶では A^n ∈ {I} ∪ {位数 3} で位数 2
   不可。奇数 n では A^n = A（位数 2）が可能 = 奇数側 cyclic
   （K3225 CRT・K3258 full-cycle witness）との整合。
4. **COR-RATIO**（K3260 open#1）: leak 家族の ratio #full/(|Aut|/N):
   偶 n ≥ 6 は **#full = 0**・奇 n = 3,5 は **ratio 1**（単一類・
   192 = 2304/12・36864 = 737280/20）。奇 n ≥ 7 の単一類は K3275 で解決（全奇数 n ≥ 3 で ratio 1・単一類・2026-12-25 1825z task 3）。
5. **構造副産物（偶奇二分）**: dim E_4×E_n = n+1（n 偶・(1_4,1_n)
   核あり）/ n+2（n 奇・核なし）・最小類 = 重量 8 の列ペア語
   C(n,2) 個（偶）/ 重量 4 の単列語 n 個（奇・台非交）。
   新確定値: **|Aut(E_4×E_7)| = 495,452,160**・n ∈ {3,5,7,8} の
   重量ヒストグラム。

## 証明の柱

(i) **脊柱**: n 偶 ≥ 6 は最小類 = 列ペア語（一意）の share-graph
J(n,2) でサイズ n−1 クリーク = n 個の star（EKR・n ≥ 6）。
S_a ∩ S_b = {R_ab}・R_ab ∩ R_ac = 列 a ⟹ Aut ↠ S_n（像は
(I,0,τ) で全体）・核 = 列毎置換。n 奇は単列語の非交台で直接
Aut ↠ S_n。
(ii) **列毎置換のアフィン解析**: φ_j(x) = A_j x ⊕ t_j について
語像の homogeneous 部の列間一致（F₂² 関数の線形⊕定数分解の一意性）
から **A_j = A_1（共通線形部）**・定数部の偶奇性
Σb' = ℓ(A⁻¹Σt) ⊕ n(c⊕c') ⊕ Σb から **Σt = 0 ⟺ n 偶**
（n 偶は c' が落ち語非依存の条件・n 奇は語毎の c' で常に達成可能）。
(iii) **下界一致**: G-EMBED（K3256）の G_n ⊆ Aut と (ii) の上界が
一致 ⟹ Aut = G_n（偶）/ H_n（奇）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約10.7秒・再実行 byte-identical
2回・meta.elapsed_sec 以外）が **10 checks ALL PASS**:

- code_invariants: n ∈ {3,5,6,7,8} の dim・ヒストグラム・最小類・
  K3221 n=6 回帰。
- spine_stars: 奇 = 単列脊柱・n ∈ {5,6,7,8} = pair-star EKR 脊柱
  （max (n−1)-clique = star・クリーク数 = n）。
- pairwise_compat: 576 対完全で **compatible ⟺ 共通線形部**
  （必要性を機械完結）。
- kernel_even (n=6,8): common-A タプル全て（24576/393216）で
  valid ⟺ Σs = 0 を両方向完全・|K_6| = 6144・|K_8| = 98304・
  G-NEC 回帰 18432。
- kernel_odd (n=3,5,7): common-A タプル全て（384/6144/98304）が
  valid・|Aut(E_3×E_4)| = 2304 ✓（K3258）。
- noncommon_sample: 2000 サンプル全 invalid。
- gembed_regression: 720 τ 全要素 + 36864 混合サンプル（K3256 回帰）。
- no4n_cycle: τ = n-cycle 固定（共役削減）で n=6: 6144・n=8: 98304
  元の完全 cycle 計算・full 4n-cycle 0。
- affine_algebra: 位数 4 ⟺ 線形部位数 2・n 偶で A^n 位数 2 不可
  （n ∈ [5,16]）・奇数側対比 18 ケース。
- published_regression: 2304/737280・|G_n| 公式 n=2..8・|Aut| 閉形式・
  新値 495452160。

## エピステミック状態

THM 1-3 は全称証明（初等・紙）。機械は n ∈ {3,5,6,7,8} の有限
アンカー（核完全列挙・576 対 compatibility 完全・脊柱クリーク完全・
no-4n-cycle n=6,8 完全）。n ≥ 9 は紙証明のみ。奇 n ≥ 7 の単一類は
K3275 で解決済み（task 3・全奇数 n ≥ 3・単一類）。両側偶 m,n ≥ 6 非正方の Aut は K3274 で解決済み（task 2）。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
