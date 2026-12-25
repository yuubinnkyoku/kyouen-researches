---
claim_id: claim-2026-12-25-0245z-oddq-grid-gcd-allparity
session: 2026-12-25 0245z fastlane
status: CLOSE
created: 2026-12-25
items: [K3234, K3235]
---

# claim: 偶数を含むgcd>1境界の全称化 + k=3因子の定理化（CLOSE）

## 出版内容

**K3234「2因子gridのパリティ制約なしgcd境界の全称定理」**:
- 主張: 全 m,n≥3 任意パリティで grid(E_m,E_n) がcyclic同値
  ⟺ gcd(m,n)=1（証明つき・Lemma 1-7 + Assembly）。
- Aut完全決定: m,n≥5・m≠n は S_m×S_n、m=n≥5 は
  (S_m×S_m)⋊C_2、m=3,n≥5 は S_3×S_n、(3,3) は 72（K3233）、
  {3,4} は 2304（全列挙）、m=4,n≥5 は V4フリップ族付き
  |Aut|=6·n!·4^n（n奇）/6·n!·2^{2n−2}（n偶）、
  (4,4) は grid(4,4)=RM(1,4)・Aut=AGL(4,2)。
- V4フリップ族: 4が唯一「2-部分集合の補集合が2-部分集合」になる
  サイズであることが列混合の源泉。n偶数は3非自明元の列数が
  mod 2合同、n奇数は制約なし。m∈{3,5,6}では混合不許可。
- 付随: 両偶数で dim G=m+n−3、3+1語なし（任意パリティ）、
  (4,偶数n)のmonodromyによる非cyclicity、K3233の(6,8),(4,12)
  見積もり修正（x^48+1=(x+1)^16(x²+x+1)^16 で候補6/7符号のみ・
  重量分布ルート23ペア生存者0・S8で機械確認）。

**K3235「k=3因子gridの全多重度gcd境界の全称定理」**:
- 主張: 奇数 n_1,n_2,n_3≥3 任意多重度で grid_3 がcyclic同値
  ⟺ pairwise coprime（証明つき・T1-T8 + Assembly）。
- Aut = (ΠS_{n_r})⋊(サイズ類ごとのS_多重度)。K3236の2つのopen
  （多重度>2のk=3・復元補題の多重度拡張）を解決。
- 付随: 重量4語=2×2×2ボックス内アフィンF_2平面（対角語
  8·ΠC(n_r,2)）、ペア計数 δ=1/2/3 の3式、軸復元の正しい不変量
  （非交差 AND 共通交差線数≠1）、σ²/σ³の正確なべき恒等式と
  軌道サイズ上界、census 4タプルで単一N-cycle 0件。

- kitA S1-S11 ALL PASS・決定的（~170秒）・kitB T1-T8 ALL PASS・
  決定的（~20秒）・ともにstdlibのみ・exit 0・
  再実行でJSON byte-identical（elapsed_secのみ変動）。

## claim本文からの修正点（着地時に判明）

- K3234ルートのAut記述「(S_m×S_n)⋊[C_2 iff m=n]・(4,4)のみ例外」は
  不完全だった: m=4,n≥5 と {3,4} にV4フリップ族が入る。最終定理は
  kit READMEの完全決定に置き換えた。
- K3235ルートの「σ²/σ³の共役議論」は不正確だった: 旧主張
  「σ²~(α,α,β)の軌道型一致」は誤り（ρ₃²とρ₃は軌道型が異なる）。
  正確なべき恒等式 σ²=(ρ₂ρ₁,ρ₁ρ₂,ρ₃²)・
  σ³=(ρ₂ρ₃ρ₁,ρ₃ρ₁ρ₂,ρ₁ρ₂ρ₃) + 軌道サイズ上界に置き換えた。
- ペア計数 c_r = Π_{s≠r}n_s−1 の経路記述は正しかったが、
  δ=2（2n_t−1）と δ=3（3）の計数は紙導出を2回誤り、機械の
  全列挙対照で確定した。

## 検証手順

1. research/experiments/grid-gcd-allparity-0245z-20261225/ のkitを
   クローンして outputs/ で
   python3 ../scripts/grid_gcd_allparity_verify.py を実行。
   期待: RESULT: ALL PASS・exit 0・~170秒。
2. research/experiments/grid3-gcd-k3-0245z-20261225/ のkitで
   python3 ../scripts/grid3_gcd_k3_verify.py を実行。
   期待: RESULT: ALL PASS・exit 0・~20秒。
3. 各outputs JSONがMANIFEST-sha256と一致すること。
4. 証明（kit README・Lemma 1-7 / T1-T8）を独立に読んで検証。
   特に: V4族のS10分類（m∈{3,5,6}混合除外・n偶数のmod 2合同）・
   monodromy議論（image(M_j)=image(ρ)^n がn偶でtranspositionに
   ならないこと）・軸復元の不変量（brute対照付き）・
   σべき恒等式（恒等式として機械検証済み）。

## CLOSE 条件

- 両kitの再実行がALL PASSで、JSON sha256がMANIFESTと一致し、
  証明Lemma 1-7/T1-T8にギャップがないこと。→ すべて満たした。

## 備考

- K3236（0155z）のrelation noteが予言したとおり、仮番号K3234/K3235
  がそのまま着地した。K3235はK3236のk=3特殊化の多重度拡張として
  上位に立ち、K3236の2つのopenを解決する。
- 11×11の状態はUNKNOWNのまま（verdictsは消費していない）。
- openとして残る: 偶数n_rを含むk=3、k≥4の全多重度、
  V4フリップ族のk≥3類似物、多重度≥3のk≥4全称（K3236残余）。
