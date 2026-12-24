# log: oddq NEG対合 + q=59抽出 (K3177) — 0830z fastlane (2026-12-24)

前セッション（0800z、K3176 SEC-CHAR）の継続。0800z残課題 (c) q=59抽出
と (d) ker B零和3分割t空間構造の両方を実施した。

## 1. 開始時の確認

- 最新main: d25670d98b（08:04Z・0800zのK3176）。並走する長期レーン
  （n11バッテリ）とw37セッションのコミットは続いているが、oddq系との
  衝突なし。0800zの残リード (a) E[j][P]行因子分解・(b) κ_j閉形式は
  本セッションでは着手せず（0800z継続の別セッションが残す可能性を
  考慮し、(c)+(d) に絞った）。
- q=59 (h=30, 3|h) は dim ker B の3|h不十分性6例目のテストケース。
  0400zパイプラインは q=53 で peak RSS 817MB・memcg 1.09GB に対し
  q=59 では不十分なため、低メモリ化が必要だった。

## 2. セッションの流れ

1. **低メモリスタックの構築（3点修正・等価性検証付き）**:
   - gf4_lite2.py: GF4Lite2 の log/alog を array('i') 直接構築
     （boxed-int の一時リスト廃止・q=59で約440MB削減）。
   - build_geometry_fast2.py: line_set を frozenset から tuple キー化
     （約230MB→112MB）+ ループ後 del。
   - oddq_census_lowmem.py: structure() で pt2lines = G['point_lines']
     参照共有（約112MB削減）。
   - check_q59prep.py で等価性: C1 テーブル (q=5,7,11,13)・
     C3 geometry (q=7,11)・C4 structure (q=7,11,13)・C2 全パイプライン
     JSON一致（別プロセス・q=11,13,19）すべて ALL PASS。
2. **q=59抽出をバックグラウンド起動**（extract_q59.py・RSS監視付き）。
   並行して (d) に着手。
3. **(d) negation involution の発見と証明**: ペアラベルのシフト
   i ↦ i+h が対合で tP を反転することに気づき、ZETA→NEG-class→
   NEG-pair→NEG-row→SUM の証明チェーンを確立。さらに V-SQ 補題
   （V={x: x^(q²)=−x} の x² は K* 非平方）から d 奇数・tP=0 二分法
   （存在⟺q≡1 mod 4・一意）を導出。0400z出力の sum_t_mod_q=0 が
   この対合で説明された。
4. **検証**: analyze_neginv.py（抽出データ q=3..43・N1-N8）と
   verify_neginv.py（模型定数から独立実装・q=5..23・V1-V8）を
   作成して ALL PASS。
5. **N9/N10 の発見**: E列の集計半々則（q≡3 mod 4）を強化すると
   ペアごと一様 (h/2) であり、行対合 ρ による w-法則
   w_{ρ(j)}=−w_j（全 (j,P) で成立・q≡3 mod 4 のみ）が
   機構であることを発見。系 RHO-FIX（ρ の不動行二分法）は
   証明済みに昇格。生 Delta レベルの法則 (L1-L4) は
   probe_delta_rho.py で全て排除（法則は u 正規化済み E レベル）。
6. **正準分割適合性（computed）**: q=11,17,41 の正準零和3分割に
   対する s の作用を確認（§6）。全称化の障害は
   s(ker2 B(E))=ker2 B(E)。
7. **出版**: K3177 item + claim + log + キット
   （research/experiments/oddq-neginv-q59-0830z-20261224/）。
   K3162/K3163/K3164 に q=59 データと適合性観測を反映。

## 3. 主結果（K3177）

- **NEG**（proved）: T(c+h)=−T(c)、tP(s(P))=−tP(P)、t_{ρ(j)}=−t_j、
  ΣtP≡0。
- **Lemma V-SQ**（proved）: x^(q²)=−x, x≠0 ⟹ x² は K* の非平方。
- **系 d 奇数**（proved・全称）: d は全奇素数qで奇数。
- **系 tP=0 二分法**（proved・全称）: tP=0 ペア ⟺ q≡1 (mod 4)。
- **系 RHO-FIX**（proved）: ρ の不動行は q≡1 (mod 4) でちょうど1個、
  q≡3 (mod 4) で0個。
- **N9**（computed）: q≡3 (mod 4) でペアごとの E 列一致数は
  ちょうど h/2（一様）。
- **N10 w-法則**（computed）: w_{ρ(j)}=−w_j が q≡3 (mod 4) で
  全 (j,P) に成立、q≡1 (mod 4) で非不動行軌道すべてで失敗。
- **正準分割s適合性**（computed・3例）: q=11 は3ブロックs-閉、
  q=17,41 は2交換+1固定（固定ブロックがtP=0ペアを含む）。
- **q=59**（computed・影例外4例目）: dim ker B = 4（最初の dim-4 例・
  3|h テストは陽性で 23/29/47/53 の連続が終了）。
  det E = 2^35·5^4·179² ≠ 0（U1 を q ≤ 59 に拡大）、
  det C = 35800²（完全平方）、**CR3 等式の最初の反例 (4 ≠ 6)**、
  Lemma SNF 初の厳密不等号 (35 ≥ 33)。
  ker は 6 原子分割・E_3 ⊕ E_3・全15非零ベクトルが零和・
  s(B_i) = B_{7−i} で s 適合4例目。予想 E3K を記録。
  抽出 1359s・peak RSS 811MB。

## 4. 検証

- verify_neginv.py: q=5..23、V1-V8 ALL PASS（fails 0）。V6 は
  dlog 偶奇と K* 全平方根探索の2手段。V8 は q≡1 (mod 4) で
  不動ペア=tP=0ペアがちょうど1個。
- analyze_neginv.py: q=3..43（13素数）、N1/N2/N7/N8 全 PASS。
- check_q59prep.py: 低メモリスタックの等価性 ALL PASS（C1/C3/C4/C2）。
- 検証は証明の一部ではない。

## 5. 残課題（次回へ）

- (a) s(ker2 B(E)) = ker2 B(E) の証明（正準分割適合性の全称化）。
  mod 4 行和判定 (K3163 補題) と s-ねじれ行恒等式のルート。
- (b) w-法則 w_{ρ(j)}=−w_j（q≡3 mod 4）の証明。E行因子閉形式
  （0800z lead (a)）がルート。N9 は w の行和から従う。
- (a') 予想 E3K（ker2 B(E_q) ≅ (E_3)^k・dim ker B = 2k・3k | h）の
  検証: q=71 (h=36) が次の抽出ターゲット（k=0 を予測）。
  q=83 (h=42) k∈{1,2}、q=89 (h=45) k∈{1,3}。
- (a'') CR3 の正しい一般関係（v2(det C) − dim ker B ∈ {0, 2}）と
  q=59 の SNF 直接計算 (γ=δ=4475 検証)。
- (d) pencil側の対合形式: Δ_{c+h}(t) と Δ_c(−t) の関係
  （K3174 PN閉形式との合成）。
- q=71 (h=36, 3|h) が次の3|hテストケース（K3164）。
