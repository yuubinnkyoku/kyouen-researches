# regcyc-class: 正則巡回部分群による #full = |G|/N の完全特徴づけ（K3260）

- session: 2026-12-25 1300z fastlane
- kit: research/experiments/regcyc-class-1300z-20261225/
- K item: K3260-regcyc-class
- 前提: K3259（FULL-CYC-CLASS・C_G(c)=⟨c⟩・#full ≥ |G|/N・等号⟺単一類）・
  K3253（GRID-CYC・grid full-cycle 計数）・K3258（leak 例外 (3,4)/(5,4) の DFS 値）

## 主張（REG-CYC-CLASS・全称・初等群論）

G を N 点上の置換群、c ∈ G を full N-cycle とする。
**R(G) := {⟨h⟩ ≤ G : h は full N-cycle}**（正則巡回部分群）とおく。
注意: 「位数 N の巡回部分群」だけでは正則とは限らない
（S_6 の ⟨(1 2 3)(4 5)⟩ は位数 6 だが軌道 3+2+1 で非正則）。
正則 ⟺ ある（⟺全ての）生成元が full cycle。

1. **LEM-CENT**（K3259 (1) の再掲）: full cycle h ∈ G に対し C_G(h) = ⟨h⟩。
2. **LEM-MU**: μ: N_G(⟨h⟩) → U(N)（ghg⁻¹ = h^{μ(g)}）は群準同型で、
   生成元の取り替えで im μ 不変。h^a ~_G h^b ⟺ ba⁻¹ ∈ im μ。
   特に **c^a ~_G c ⟺ a ∈ im μ**。
3. **LEM-ORBIT**: R 上の G-軌道 O ごとに、⟨h⟩ ∈ O なる full cycle は
   ちょうど {g h_O^a g⁻¹ : g ∈ G, a ∈ U(N)} で、その中の G-共役類は
   剰余類群 U(N)/im μ_{C_O} と全単射対応し、各類のサイズはちょうど |G|/N。
4. **THM-COUNT**:
   **#full(G) = (|G|/N) · Σ_{O ∈ R/G} φ(N)/|im μ_{C_O}|**・
   **#classes = Σ_O φ(N)/|im μ_{C_O}|**（各項は正整数）。
   特に **#full は常に |G|/N の正整数倍で、倍率 = 類数**
   （K3259 の下界 #full ≥ |G|/N の精密化）。
5. **THM-EQUAL-CHAR**: **#full(G) = |G|/N ⟺ (i) G は R 上推移的・
   (ii) μ: N_G(⟨c⟩) → U(N) が全射**。|im μ| は軌道上一定なので (ii) は
   代表の選択に依存しない。
6. **欠陥モードの分解**: 等号の破れは2つの独立なモードに分解される:
   - 乗数欠陥（単一軌道・im μ ⊊ U(N)）: C_N 正則（ratio φ(N)）・D_5・D_8（ratio 2）
   - 多軌道欠陥（複数軌道・各軌道 μ 全射）: **Hol(C_8)**（2 正規部分群・ratio 2）・
     **A_9**（2 軌道 × 3360・ratio 2）
   - 複合: **Hol(C_9)**（軌道 {⟨c⟩}, {⟨4x+1⟩, ⟨4x+2⟩}・第2軌道の im μ は
     {1,4,7} 位数 3・ratio 3 = 1+2）
   K3259 の反例（C_6・C_8 正則）は「c の冪のみ」の現象だったが、
   Hol(C_8)/Hol(C_9) は c の冪でない full cycle を含む初の等号破れ例。
7. **COR-GRID**: gcd(m,n)=1 の grid 群 S_m×S_n は (i)+(ii) を満たす
   （(i) m-cycle/n-cycle の共役一意性・(ii) N(⟨σ⟩)×N(⟨τ⟩) → U(m)×U(n) ≅ U(mn)
   が CRT で全射）⟹ 単一類・**#full = (m−1)!(n−1)!**
   （K3253 GRID-CYC 計数の構造的再導出）。
8. **COR-ALTN**: N 奇 ≥3 の A_N の full N-cycle は**ちょうど 2 類**で
   #full = 2|A_N|/N。REG-CYC-CLASS 内部では軌道×乗数のトレードオフで再現:
   各軌道の im μ = E_N := {a ∈ U(N) : x↦ax が Z_N 上偶}（符号準同型の核）で
   **#orbits = 2/[U(N):E_N]**・#classes = #orbits·[U(N):E_N] = 2。
   - E_N ⊊ U(N): 単一軌道 × 2 類（N=5,7・E_p = QR(p) は Zolotarev）
   - E_N = U(N): 2 軌道 × 1 類（**N=9・E_9 = U(9) で全乗数が偶置換**・
     |N_{A_9}(⟨c⟩)| = 54 は Hol(C_9) ≤ A_9 と一致）
   古典ルート（C_{S_N}(h) = ⟨h⟩ ≤ A_N ⟹ S_N 類がちょうど 2 分裂）と同じ答え。
9. **COR-POW**（K3259 open の解決）: c^a が full ⟺ gcd(a,N)=1（⟨c⟩ 内では
   φ(N) 個）・c^a ~_G c ⟺ a ∈ im μ・c の冪はちょうど φ(N)/|im μ| 類を寄与。
10. **APP-LEAK**: leak 例外 (3,4) の Aut（位数 2304・N=12）は
    (i) R = 48 部分群が単一軌道・(ii) im μ = U(12) = {1,5,7,11} が全射
    ——この2つの軽い検査だけで単一類・#full = 192 = 2304/12 が出る
    （K3259 の共役閉包直接計算と独立な構造証明書）。大きな Aut
    （(5,4) の 737280 等）でも構造記述があれば (i)+(ii) の検査だけで
    等号認証できるテンプレート。

## 証明の骨格

LEM-MU: g ∈ N_G(⟨h⟩) ⟹ ghg⁻¹ は ⟨h⟩ の full cycle 生成元 = h^{μ(g)}
（μ(g) ∈ U(N)・一意）。積の準同型性は (g₁g₂)h(g₁g₂)⁻¹ = g₁h^{μ(g₂)}g₁⁻¹。
h^a ~ h^b ⟺ ∃g ∈ G: gh^ag⁻¹ = h^b ⟺（g⟨h⟩g⁻¹ = ⟨h⟩ を導出し）
μ(g)a ≡ b (mod N) ⟺ ba⁻¹ ∈ im μ。LEM-ORBIT: ⟨h⟩ ∈ O ⟹ h = gh_O^a g⁻¹、
類の対応は LEM-MU、サイズは LEM-CENT。THM-COUNT: 軌道ごとの和。
THM-EQUAL-CHAR: K3259 (3)（等号⟺単一類）と LEM-ORBIT（単一類⟺
1 軌道かつ剰余類群自明）。COR-ALTN の軌道数式: R は S_N 単一軌道で
#orbits = |R|/(|A_N|/|A_N∩Hol|) = 2|Hol∩A_N|/|Hol| = 2/[U(N):E_N]
（N 奇で並進は全て偶・Hol の奇元は奇乗数のみ）。

## 検証（computed・有限完全・決定的）

単一ファイル検証器 scripts/regcyc_class_verify.py
（stdlib のみ・決定的・約 17 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）。**8 checks ALL PASS**:

| check | 内容 |
|---|---|
| formula_groups | 22 群（全て full cycle を含む）で THM-COUNT を直接列挙と照合: 類分割 vs 予測（軌道ごと・合計）・各類サイズ = \|G\|/N・EQUAL-CHAR 同値・ratio = 類数・#full = \|R\|·φ(N)・剰余類群 U(N)/im μ との対応 |
| expected_values | 40+ 件の紙計算値（計数・類数・軌道数・等号フラグ） |
| defect_modes | 乗数欠陥 5 群・純多軌道 2 群（Hol(C_8), A_9）・複合（Hol(C_9)） |
| zolotarev | E_N 計算・E_p = QR(p) (p=5,7)・E_9 = U(9)・A_N 2 類トレードオフ・S_N 全射 |
| pow_cor | c^a full ⟺ gcd(a,N)=1・c^a ~ c ⟺ a ∈ im μ（7 群・全単位数） |
| stab34_structural | stab 2304 健全性 + (i)+(ii) ⟹ 単一類（192 = 2304/12） |
| grid_rederive | 4 grid 群で (i)+(ii) ⟹ #full = (m−1)!(n−1)! |
| k3259_regression | C_6 2>1・C_8 4>1・D_6 2=2 単一類・grid(3,5) 48・stab(3,4) 192 単一類・下界全群・ratio=類数全群 |

検査群: C_6/C_8/C_9 正則・D_5/D_6/D_8・Hol(C_5)/Hol(C_7)/Hol(C_8)/Hol(C_9)・
S_4/S_5/S_6・A_5/A_7/A_9（|A_9| = 181440 全列挙）・grid (3,4)/(3,5)/(3,7)/(5,6)・
S_3 wr S_2（72・#full 12）・Aut(E_3×E_4) stab（2304）。

## エピステミック状態

- LEM-CENT/LEM-MU/LEM-ORBIT/THM-COUNT/THM-EQUAL-CHAR/COR-GRID/
  COR-ALTN/COR-POW は全称証明（紙・初等群論）。機械は 22 群の有限
  アンカー（直接列挙との完全一致・A_9 は 181440 元の全列挙含む）。
- Hol(C_8)/Hol(C_9) の full cycle 目録は有限完全列挙。
- (5,4) の単一類は引き続き K3259 の導出（DFS 等号 + 補題）。
  本キットの APP-LEAK は (3,4) の直接構造認証のみ。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
