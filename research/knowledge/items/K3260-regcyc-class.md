---
id: K3260-regcyc-class
kind: theorem-package
status: proved
topics: permutation-group, conjugacy-class, full-cycle, regular-cyclic-subgroup, normalizer, multiplier-map, orbit-counting, alternating-group, zolotarev, holomorph, grid-group, product-code, automorphism-group
aliases: [regular cyclic subgroup classification, REG-CYC-CLASS, THM-COUNT formula #full = (|G|/N) sum phi(N)/|im mu|, THM-EQUAL-CHAR equality iff transitive on R and mu surjective, LEM-MU multiplier homomorphism, COR-GRID structural rederivation of GRID-CYC count, COR-ALTN A_N has exactly 2 full-cycle classes, E_N even multipliers, E_9 = U(9) all multipliers even, Hol(C_9) contained in A_9, Hol(C_8) two normal regular cyclic subgroups ratio 2, Hol(C_9) compound defect ratio 3, COR-POW c^a conjugate iff a in im mu, APP-LEAK (3,4) structural certificate 48 subgroups single orbit mu surjective, APP-LEAK (5,4) structural certificate 4608 subgroups single orbit mu surjective U(20)]
relations:
  - type: resolves-open
    target: K3259
    note: "K3259 open「単一共役類性の群論的特徴づけ（等号 #full=|G|/N を満たす推移的群のクラス）」と「c の冪のうち full cycle になる個数 φ(N) と |G|/N の関係の一般論」を解決。正体は正則巡回部分群の軌道構造: 等号 ⟺ (i) R 上推移的 + (ii) 乗数写像 μ: N_G(⟨c⟩) → U(N) 全射。#full = (|G|/N)·Σ_O φ(N)/|im μ_O| で倍率 = 類数。破れは乗数欠陥（C_N・D_5・D_8）と多軌道欠陥（Hol(C_8)・A_9）の2モードに分解され、Hol(C_9) は複合。"
  - type: related
    target: K3253
    note: "COR-GRID: gcd(m,n)=1 の grid 群が (i)+(ii) を満たすこと（m-cycle/n-cycle 共役一意性 + CRT による U(m)×U(n) ≅ U(mn) 全射）から #full = (m−1)!(n−1)!・単一類を構造的に再導出。K3253 GRID-CYC の直接計数と独立なルートで同一値。"
  - type: related
    target: K3258
    note: "leak 例外 (3,4) Aut（2304・N=12）の #full = 192 = |Aut|/N 単一類を (i) R 48 部分群単一軌道 + (ii) im μ = U(12) の2検査で構造認証（K3259 の共役閉包直接計算と独立）。大きな Aut でも構造記述があれば (i)+(ii) だけで等号認証できるテンプレートを提供。(5,4)（737280・N=20）への適用は 2026-12-25 1300z leak54 kit で完了（(i) R 4608 単一軌道 + (ii) im μ = U(20)・全要素収集 DFS による共役閉包直接計算とも一致）。"
  - type: related
    target: K3273
    note: "本項目の open#1「leak 家族 Aut(E_m×E_4) m≥7 と Aut(E_4×E_6) で ratio が 1 を超えるか」を K3273 AUT4N-COMPLETE で解決: Aut(E_4×E_n) の完全決定（n ≥ 6 偶は Aut = G_n で #full = 0・ratio 0・R(Aut) = ∅・EQUAL-CHAR は空虚充足）から偶数側は ratio 1 を超えないことが確定。奇 n = 3,5 は ratio 1（単一類・(i)+(ii) 充足）。奇 n ≥ 7 の単一類は open。"
  - type: related
    target: K3275
    note: "open_questions の「奇 n ≥ 7 の leak 家族 H_n での単一類検査」を K3275 HNFULL が解決: THM-HN-FULL の完全特徴づけから #full(H_n) = |H_n|/(4n)（全奇数 n ≥ 3）が従い、THM-EQUAL-CHAR により (i) R 上推移 + (ii) μ 全射は自動的に充足（計数ルートで単一類が証明されるため直接認証は不要）。n=7: 17,694,720・n=9: 15,854,469,120・n=11: 22,830,435,532,800・n=13: 48,217,879,845,273,600。"
artifacts:
  - research/experiments/regcyc-class-1300z-20261225/README.md
  - research/experiments/regcyc-class-1300z-20261225/scripts/regcyc_class_verify.py
  - research/experiments/regcyc-class-1300z-20261225/outputs/regcyc_class_verify.json
  - research/experiments/regcyc-class-1300z-20261225/outputs/regcyc_class_verify.log
  - research/experiments/leak54-singleclass-1300z-20261225/README.md
  - research/experiments/leak54-singleclass-1300z-20261225/scripts/leak54_singleclass_verify.py
  - research/experiments/leak54-singleclass-1300z-20261225/outputs/leak54_singleclass_verify.json
  - research/experiments/leak54-singleclass-1300z-20261225/outputs/leak54_singleclass_verify.log
open_questions: "[2026-12-25 1825z 更新: open#1 は K3273 で解決（偶 n ≥ 6 は #full = 0・ratio 0・R(Aut) = ∅・奇 n=3,5 は ratio 1。ratio > 1 の可能性は奇 n ≥ 7 にのみ残る）。] [2026-12-25 1825z task 3 更新: 奇 n ≥ 7 の H_n 単一類検査は K3275 で解決（#full = |H_n|/(4n) 全奇数 n ≥ 3 ⟹ 単一類・(i)+(ii) は THM-EQUAL-CHAR から従う）。E_N（偶乗数群）の合成数 N での符号閉公式（Lerch 型・機械範囲は N ≤ 9・素数は Zolotarev）。#orbits ≥ 3 の例の探索（Hol(C_N) の N ≥ 10・一般の推移群での多軌道の組合せ論）。[2026-12-25 1300z 更新: APP-LEAK テンプレートの (5,4) 直接適用は leak54 kit で完了（(i) R 4608 単一軌道 + (ii) im μ = U(20) で単一類・#full = 36864 を full cycle 列挙なしに構造認証・全要素収集による直接計算とも一致）。]"
date: 2026-12-25
session: 2026-12-25 1300z fastlane (1825z update)
---

# 正則巡回部分群による full N-cycle 類構造の完全特徴づけ REG-CYC-CLASS（K3259 open の解決）

## 主張（proved・全称・初等群論）

G を N 点上の置換群・c ∈ G を full N-cycle とする。
**R(G) = {⟨h⟩ ≤ G : h は full N-cycle}**（正則巡回部分群）とおく
（位数 N の巡回部分群は正則とは限らない: S_6 の ⟨(1 2 3)(4 5)⟩ は非正則の反例）。

1. **LEM-MU**: μ: N_G(⟨h⟩) → U(N)（ghg⁻¹ = h^{μ(g)}）は群準同型・
   生成元取り替えで im μ 不変。**h^a ~_G h^b ⟺ ba⁻¹ ∈ im μ**。
2. **THM-COUNT**: full N-cycle の G-共役類は R 上の軌道 O ごとに
   剰余類群 U(N)/im μ_{C_O} と全単射し、各類のサイズはちょうど |G|/N。
   **#full(G) = (|G|/N)·Σ_O φ(N)/|im μ_{C_O}|**・
   **#classes = Σ_O φ(N)/|im μ_{C_O}|**。特に #full は |G|/N の正整数倍で
   **倍率 = 類数**（K3259 下界の精密化）。
3. **THM-EQUAL-CHAR**: **#full = |G|/N ⟺ (i) R 上推移的 + (ii) μ 全射**。
4. **欠陥モード**: 乗数欠陥（C_N 正則 ratio φ(N)・D_5/D_8 ratio 2）と
   多軌道欠陥（**Hol(C_8)**: 2 つの正規正則巡回部分群・ratio 2・
   **A_9**: 2 軌道×3360・ratio 2）。**Hol(C_9)** は複合（第 2 軌道の
   im μ = {1,4,7}・ratio 3 = 1+2）。Hol(C_8)/Hol(C_9) は c の冪でない
   full cycle を含む初の等号破れ例（K3259 の反例はすべて c の冪のみ）。
5. **COR-GRID**: grid 群 S_m×S_n（gcd=1）は (i)+(ii) を満たし
   #full = (m−1)!(n−1)!・単一類（K3253 の構造的再導出）。
6. **COR-ALTN**: N 奇 ≥3 の A_N の full N-cycle は**ちょうど 2 類**。
   各軌道 im μ = E_N（偶乗数群 = 符号準同型の核）で
   #orbits = 2/[U(N):E_N]・#classes = #orbits·[U(N):E_N] = 2。
   E_N ⊊ U(N) なら単一軌道×2 類（N=5,7・E_p = QR(p) Zolotarev）・
   **E_N = U(N) なら 2 軌道×1 類（N=9・全乗数が偶置換・
   N_{A_9}(⟨c⟩) = Hol(C_9) ≤ A_9・位数 54）**。
7. **COR-POW**: c^a が full ⟺ gcd(a,N)=1・c^a ~_G c ⟺ a ∈ im μ・
   c の冪は φ(N)/|im μ| 類を寄与（K3259 open の解決）。
8. **APP-LEAK**: (3,4) leak Aut（2304）は (i) R=48 単一軌道 +
   (ii) im μ = U(12) だけで単一類・192 = 2304/12 が従う
   （K3259 共役閉包計算と独立な構造証明書・大きな Aut への認証テンプレート）。
   (5,4) leak Aut（737280・N=20）への適用は 2026-12-25 1300z
   leak54-singleclass kit で完了: (i) R=4608 単一軌道 + (ii) im μ = U(20)
   だけで単一類・36864 = 737280/20 が従い、全要素収集 DFS による
   共役閉包直接計算（= 36864 全体）と一致。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・約 17 秒・決定的・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**8 checks ALL PASS**。22 群（C_6/C_8/C_9 正則・D_5/D_6/D_8・
Hol(C_5)/C_7/C_8/C_9・S_4/S_5/S_6・A_5/A_7/A_9（181440 元全列挙）・
grid (3,4)/(3,5)/(3,7)/(5,6)・S_3 wr S_2・Aut(E_3×E_4) stab）で
THM-COUNT を直接類列挙と完全照合（軌道ごとの類数・合計・各類
サイズ = |G|/N・EQUAL-CHAR 同値・ratio = 類数・#full = |R|·φ(N)）。
40+ 件の紙計算値・欠陥モード分解・E_N/Zolotarev・COR-POW・
stab 構造認証・grid 再導出・K3259 回帰（C_6 2>1・C_8 4>1・D_6 2=2・
grid(3,5) 48・stab 192）すべて一致。

2026-12-25 1300z 追試（leak54-singleclass kit・5 checks ALL PASS・
約 31 秒・決定的）: (5,4) の EQUAL-CHAR 適用（(i)+(ii) の2検査で
単一類・#full = 36864 を構造認証）と全要素収集 DFS による共役閉包
直接計算の一致・(3,4) 回帰（2304/192・R 48・U(12)）。

## エピステミック状態

(1)〜(8) は全称証明（紙・初等群論）。機械は 22 群の有限アンカー
（A_9 は 181440 元の全列挙を含む）。Hol(C_8)/Hol(C_9) の full cycle
目録は有限完全列挙。(5,4) の単一類は 2026-12-25 1300z leak54 kit で
直接認証（Aut 全 737280 元収集・共役閉包 = 36864 全体・
EQUAL-CHAR の (i) R 4608 単一軌道 + (ii) im μ = U(20) の 2 ルート
一致・K3259 は導出から直接認証へ昇格）。11×11 空盤の勝敗 UNKNOWN
は不変・verdicts は不消費。
