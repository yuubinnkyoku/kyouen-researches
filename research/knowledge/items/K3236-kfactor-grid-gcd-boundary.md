---
id: K3236
title: "k因子gridのgcd≠1境界の全称定理（奇数・多重度≤2）: n_1,…,n_k がすべて奇数≥3・k≥2・どの値も3回以上現れないとき、grid_k(E_{n_1},…,E_{n_k}) がcyclic同値 ⟺ n_r がpairwise coprime。さらに n_r がすべて互いに異なるとき Aut(grid_k) = Π_r S_{n_r}（軸置換なし）。K3233がconjectureとして残したk≥3方向を多重度≥3の残余ケースを除いて解決。決定的発見はK3233の障害診断の修正: gridの双対符号はk≥3でもハイパーグラフサイクル空間（ker ∂ = 全双曲平面和が偶）のままで、K3233のLemma 1（G^⊥ = Z⊕span{J}）とmod-J引数が全k≥2にそのまま一般化される（線和ではなく双曲平面和がk部ハイパーグラフの頂点関数）。新規の本来の障害は復元ステップで、ペアカウント c(x,y) = 2^{d−1}·Π_{等軸}n_s − 1（d=1 ⟺ c偶・d=1値はサイズごとにdistinct）から座標構造を復元（distinctサイズ: ≡_r = D_s閉包でAut = Π S_{n_r}を確定）、サイズがちょうど2回繰り返す場合はスライス引数（C = D_a∪D_b の連結成分 = ν×νスライス、単一N-cycleなら q_β = π^F|_β が単一ν²-cycleかつ正方形保存 → K3233のk=2黒箱で gcd(ν,ν)=1 が必要となり矛盾）。多重度≥3のタプルは (3,3,3),(3,3,3,3),(3,3,3,5),(5,5,5) で次元ルート・重量分布ルートによりペアごと有限完全に非cyclicity確定（全称はopen）。混合軸置換要素が単一N-cycleにならないことの独立証明（π^mの軌道長評価 Πν^{s−1} ≤ g ≤ Πs < Π3^{s−1} ≤ Πν^{s−1} の矛盾）と3タプル全列挙census（1080/4320/29808要素・0件）も添付"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, gcd-boundary, k-factor, hypergraph, cycle-space, automorphism, affine-plane, pair-count, reconstruction, slice-argument, weight-distribution, dimension-route
aliases: [k-factor gcd boundary theorem, hypergraph cycle space dual lemma, affine plane min supports, pair-count reconstruction, slice exclusion, mixed axis-permutation exclusion]
relations:
  - type: resolves-open
    target: K3233
    note: "K3233が『k≥3はconjecture』として残した方向（非互いに素→非cyclic）を、値の多重度≤2の条件下で全称証明。残余（多重度≥3）は4タプルで計算完備・全称はopen。またK3233ログの障害診断を修正: 双対はk≥3でもサイクル空間のまま（線和の混同が誤り）で、真の障害はwt-4要素（アフィン平面）からの座標復元のみだった"
  - type: extends
    target: K3233
    note: "k=2のLemma 1-6を全k≥2に一般化（Lemma 1はそのまま・Lemma 3-4はアフィン平面とペアカウントに置換・Lemma 6スライス引数はK3233のLemma 3-6をk=2黒箱として使用）"
  - type: related
    target: K3230
    note: "互いに素方向（⟸）の構成的結果が定理の(⇐)側とU6/U7の陽性制御（(3,5),(3,5,7),(3,5,11)で重量分布一致・単一N-cycle構成）"
  - type: related
    target: K3232
    note: "k因子CRTフレームワークの非互いに素側の境界が奇数・多重度≤2で定理化され、両側が閉じた"
  - type: related
    target: K3223
    note: "E_3×E_3非cyclicityは(3,3)特殊化（K3233経由）。(3,3,3)は本項の残余ケースで重量分布ルートにより計算完備"
  - type: related
    target: claim-2026-12-25-0245z-oddq-grid-gcd-allparity
    note: "並走セッション（0245z）がclaim OPEN済みの仮番号K3235『k=3因子の定理化』（奇数n_1,n_2,n_3・cyclic⟺pairwise coprime・Aut=Π S_{n_r}⋊[等サイズ軸置換]・同じ双対補題修正とペアカウントに基づく独立ルート）と本項のk=3特殊化が対象重複。本項はk≥2全般（多重度≤2）・混合軸置換排除の一般補題・k=4タプル4個の計算完備で独立の寄与。彼らのK3235が着地した場合、k=3全ケース（多重度≥3含む）と繰り返しサイズでのAut決定はそちらが上位になる"
artifacts:
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/scripts/kfactor_noncyclicity_verify.py
    role: verifier
    note: "U1-U8全チェック（stdlibのみ・決定的・~5秒・exit 0）: U1構造13タプル、U2双対補題7タプル+k=2正方形回帰、U3最小重量4・wt4=アフィン平面297=81+216（全列挙==構成的列挙）、U3bペアカウント公式4タプル全ペア被覆+パリティ分離+d=1値distinct+(3,5,7)座標復元端末間+(3,3,5)スライス成分、U4円分因数分解（既約次数=φ(d)/ord_d(2)・N≤63試行割り一致）、U5次元ルート(3,3,9)(5,5,5)、U6重量分布ルート8タプル全列挙0一致+互いに素制御3タプル、U7純積軌道回帰+構成的105-cycle、U8混合σ全列挙census 3タプル0件"
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/outputs/kfactor_noncyclicity_verify.json
    role: data
    note: "チェック別記録・タプル別ルート結果・決定的（再実行でbyte-identical・runtimeはlogのみでJSONから除外）"
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/README.md
    role: proof
    note: "定理(T)の完全証明: Lemma 1（双対=サイクル空間・全k≥2・線和混同の修正）、Lemma 2（mod-J引数の逐次一般化）、Lemma 3（最小重量4・wt4=アフィンF2平面・census 297=81+216）、Lemma 4（ペアカウント公式・パリティ・d=1値distinct）、Lemma 5（distinctサイズでの復元・Aut=Π S_{n_r}）、Lemma 6（スライス排除・サイズ2回繰返し・K3233黒箱）、Lemma 7（純積軌道公式）、Assembly、仮定の使用箇所、混合軸置換の排除備考、残余ケースの正確な記録"
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/outputs/kfactor_noncyclicity_verify.log
    role: data
    note: "クリーン実行のstdout（RESULT: ALL PASS・exit 0）"
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/kfactor-grid-gcd-boundary-0155z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README Lemma 1-7 + Assembly（初等・Whitney不要・k=2黒箱のみK3233既出版）。機械検証: U1-U8 ALL PASS・決定的・~5秒。独立ルート: 次元ルート2タプル・重量分布ルート8タプル（Aut定理不使用・ペアごと有限完全）・混合σ全列挙3タプル"
open_questions: "サイズが3回以上現れるタプルの全称非cyclicity（(3,3,3),(3,3,3,3),(3,3,3,5),(5,5,5)は計算完備・全称はopen・スライス還元が再帰的に同じ問題になるため）、繰り返しサイズでのAut(G_k)の決定（スライスごとの(ρ,κ)⋊C_2のcross-slice整合性未解決）、偶数を含む一般分類"
---
