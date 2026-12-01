---
id: K1511
title: "G0 = P0（p0のベクトル安定化群）の特定と |G0| = q⁴(q²−1)（奇素数冪qの全称証明・Sp(W)⋊Heis構成）: perm核は自明で旧/z期待値は誤りと確定、偶数qはSS/enum実証+trace障害、keycensus q=23,25,27,29,31,37,41（最大24.95億ペア全census）がK1507閉形式と厳密一致、点軌道閉形式 e2系=q(q+1)・e1=q³"
kind: theorem
status: proved
topics: [geometry, verification, group-theory]
aliases: []
relations:
  - {type: extends, target: K1507, note: "K1507が仮定していた群G0自体を特定: G0 = P0 := {g∈Sp(4,q): g·p0 = p0（ベクトルとして厳密）}、|G0| = |P0| = q⁴(q²−1)。K1507の補題1（Nの点軌道3個）・補題2（平方和推移性）が具体的行列群上で再解釈される。次候補(b)「q=23,25,27のkey軌道表」をkeycensusで消費（全ペアcensusが全閉形式と厳密一致、全key impure=0、P1/P2単一軌道も実測 orbits=1/1）。次候補(a)「P3–P6 key内推移性」に向け stabデータ（|Stab(e2)|=q³(q−1)、|Stab(e1)|=q(q²−1)、点軌道閉形式 p0:1 / e2,e0,p0+e2,e0+e2:q(q+1) / e1:q³）を供給。"}
  - {type: extends, target: K1505, note: "K1505系の|perm(G0)|期待値について、P0は非自明スカラーを含まない（λI·p0=λp0≠p0）ためperm核は自明で、|perm(G0)| = q⁴(q²−1)（z=1）。旧い/z除算の期待値は誤りと確定し、SS全実測値（q=2..13）と整合。"}
  - {type: extended_by, target: K1516, note: "K1511課題(b)「偶数qの構成的証明」をK1516が解決: N=P0=K⋊L・|G0|=q⁴(q²−1)が全素数冪q・標数非依存で構成的に証明された。ただし修正あり: ⟨τ_e0,τ_e2⟩=⟨E12(1),E21(1)⟩の語成分はF_pに留まりq=p^k(k≥2)ではSL(2,p)部分しか生成しない（q=4で|⟨τ_e0,τ_e2⟩|=6≠60を実測）。正しい証明はL=full lift+全初等行列liftのτ-語（p=2: Frobenius平方根、p奇: 平方差）+古典的生成事実。少数生成子N-BFSは素数q限定と判明、フル生成子BFS（q≤5・全q³生成子）に置換して|N|=q⁴(q²−1)を再実証。"}
artifacts:
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/w47-PROOF.md, role: proof, note: "定理D''（奇素数冪qでG0=P0）の構成的証明: (a) Sp(W)⊆G0（canonical W-transvection q+1方向がSL(2,q)を生成）、(b) Heis⊆G0（H(w)=τ_canon(p0+w)τ_canon(w)⁻¹=h2(w)^{1/w_f²}、素数qは直接冪、q=p^e(e≥2)は平方差分解X=H(μw)H(νw)⁻¹）、(c) 中心元語 τ_{p0,λ}=[h_A H(e2) h_A⁻¹, H(e0)]、A=[[0,1],[−1,λ/2]]（標数3退化の注意つき）。§2 偶数qのtrace障害とq=4 witness。§4 keycensus結果表"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/w47.js, role: verifier, note: "単一ファイルkit。モード: fieldcheck/ss（SS修正: Schreier生成子 σ=u_{g(x)}⁻¹∘g∘u_x、レベル挿入時base切り下げ）/enum（q≤5全列挙、q=4は3840）/p0perm（(A,ψ,t)全単射）/stab/keycensus/sl2gen/comm/decomp/buildg/p12/mitm/c2scan/calib"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/README.md, role: manifest, note: "kit manifest・結果サマリ・K1507との関係・定型開示"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q27.txt, role: data, note: "q=27（P=3,DEG=3）: 全20440点2.1億ペアcensus、31 key（=q+4）全閉形式一致、15 key FULL-SINGLE-ORBIT・16 key CAPPED(30k純度サンプル)、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q29.txt, role: data, note: "q=29: 全25260点3.19億ペアcensus、33 key（=q+4）全閉形式一致、16 key FULL-SINGLE-ORBIT（P2 365,835・P3 12,180・P6全t-class coll 24,389を含む完全列挙単一軌道）・17 key CAPPED(30k純度サンプル)、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q31.txt, role: data, note: "q=31: 全30784点4.74億ペアcensus、35 key（=q+4）全閉形式一致、16 key FULL-SINGLE-ORBIT（P3 14,880・P6全t-class coll 29,791を含む）・19 key CAPPED(30k純度サンプル)、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q37.txt, role: data, note: "q=37: 全52060点13.55億ペアcensus、41 key（=q+4）全閉形式一致、19 key FULL-SINGLE-ORBIT（P3 25,308・P6全18 t-class coll 50,653を含む）・22 key CAPPED(30k純度サンプル)、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q41.txt, role: data, note: "q=41: 全70644点24.95億ペアcensus、45 key（=q+4）全閉形式一致、21 key FULL-SINGLE-ORBIT（P3 34,440・P6全20 t-class coll 68,921を含む）・24 key CAPPED(30k純度サンプル)、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q25.txt, role: data, note: "q=25: 1.32億ペアcensus、29 key 全一致、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_keycensus_q23.txt, role: data, note: "q=23: 8088万ペアcensus、27 key 全一致、14 key FULL、impure=0"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_ss_q2.txt, role: data, note: "SS: q=2 |perm(G0)|=48=q⁴(q²−1) 厳密一致（以下 q=3..13 全一致、q=4 enum全列挙3840）"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_sl2gen_q49.txt, role: data, note: "sl2gen: canonical W-transvectionがSL(2,q)を生成、q=2..49全一致"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_comm_q49.txt, role: data, note: "comm: 中心元交換子語が全λで行列一致、奇q=3..49（3の冪を含む）全ok"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_decomp_q49.txt, role: data, note: "decomp: P0独立サンプルのG0因子分解が行列完全一致、奇q=3..49"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_mitm_q4.txt, role: data, note: "q=4の標数2中心元語witness（depth-6、MITM発見）: trace障害を迂回する混合方向語"}
  - {path: research/experiments/w47-g0-equals-p0-stabilizer-20261201/outputs/w47_stab_q13.txt, role: data, note: "stab: 点軌道 e2=182=q(q+1)、e1=2197=q³、|Stab(e2)|=26364=q³(q−1)、|Stab(e1)|=2184=q(q²−1)（q=3..13全integer=true）"}
---
# G0 = P0（ベクトル安定化群）の特定・|G0| = q⁴(q²−1)・keycensus q≤41

## 主結果

1. **定理 D''（全称証明、奇素数冪 q）**: repo 流の正準
   G0 := ⟨τ_u : u canonical projective rep, u ⊥ p0⟩ は
   **P0 = {g ∈ Sp(4,q) : g·p0 = p0（ベクトルとして厳密）} と一致し、
   |G0| = q⁴(q²−1)**。
   構成: (a) Sp(W) ≅ SL(2,q) ⊆ G0、(b) Heis ⊆ G0、(c) 中心元語
   τ_{p0,λ} = [h_A·H(e2)·h_A⁻¹, H(e0)]（A=[[0,1],[−1,λ/2]] ∈ SL(2,q)）。
   Sp(W)·Heis（中心込みq³群）で位数 q⁴(q²−1) に達し、P0 = Sp(W) ⋉ Heis。
2. **perm核は自明**: P0 は非自明スカラーを含まない（λI·p0 = λp0 ≠ p0）。
   よって |perm(G0)| = q⁴(q²−1)（z=1）。旧 K1505 流の /z 除算は誤り。
   SS 修正版で q = 2..13 全て厳密一致、enum（brute-force）で q ≤ 5 一致
   （q=4 は 3840 全列挙）。
3. **trace 障害（標数 2、否定的構造観察）**: 標数 2 では Heisenberg 交換子が
   消え、ψ-canceling な H-語の中心値は常に trace-0 部分空間（u²+u 型）に
   留まる。よって trace(c) ≠ 0 の中心元語は混合方向 (u0≠0, u3≠0) の
   transvection を含む必要がある。q=4 で depth-6 語 witness を MITM 発見。
   偶数 q の構成的証明は今後課題（実証は q ∈ {2,4,8} SS 一致 + q=4 全列挙）。
4. **keycensus（K1507 次候補 (b) の消費）**: K1507 classifyPair の全ペア
   census を q = 5, 9, 13, 23, 25, 27, 29, 31, 37, 41 で実行（q=41 は 24.95 億ペアの完全列挙）。
   **全 key の厳密カウントが K1507 閉形式（P1=q³(q+1), P2=q³(q+1)/2,
   P3=q(q²−1)/2, P4=q³(q²−1), P5=q³(q²−1)/2, P6=q⁵(q−1)/2,
   collinear総計=(q−1)q³/2, t-class数=(q−1)/2, per-tclass coll=q³,
   per-tclass nc=q³(q²−1), distinct keys=q+4）と厳密一致**。
   per-key BFS: q≤13 は全 key FULL-SINGLE-ORBIT、q=23,25,27 は小key FULL・
   大key は 30k 純度サンプル、いずれも impure=0。q=29 では P2（365,835 ペア・
   完全BFS）も加わり、q=29/31 とも P6 全 t-class の collinear key
   （24,389 / 29,791 ペア・完全BFS）が単一軌道として機械確定（q=37 も同様: P3 25,308・
   P6 全 18 t-class coll 50,653 ペア・完全BFS、19 key FULL）。
   P1/P2 単一軌道（p12 モード）も q = 5..27（23,25,27 含む）で orbits=1/1。
5. **点軌道閉形式（stab、q = 3..13 実測 + K1507 補題1と整合）**:
   p0: 1、e2/e0/p0+e2/e0+e2: q(q+1)、e1: q³。
   |Stab_G0(e2)| = q³(q−1)、|Stab_G0(e1)| = q(q²−1)。

## 証明と実験の区別

全称証明: 定理 D''（奇素数冪 q のみ。構成 (a)(b)(c) + 位数一致）。
有限機械検証: SS q=2..13、enum q≤5、sl2gen q=2..49、comm/decomp 奇 q=3..49、
buildg q=3..13、stab q=3..13、keycensus q∈{5,9,13,23,25,27,29,31,37,41}、p12 q=5..27。
未解決: 偶数 q での G0 = P0 の構成的証明（trace 障害の迂回語の系統的構成）、
P3–P6 key 内推移性の全称証明（stab データが道具）。
次候補 (c)「keycensus q=29,31 拡張」は本項で消費済み（さらに q=37, 41 まで拡張。q=43 以降は 1 コール制約でチェックポイント化が必要）。

## 接続

- K1507: 群 G0 の特定で補題1/2を P0 上に着地させ、次候補 (b) を消費。
  P3–P6 key 内推移性（次候補 (a)）には Stab_G0(e2) = q³(q−1) 等の
  安定化群データが直接使える。
- K1505: |perm(G0)| = q⁴(q²−1)（z=1）を確定し、旧 /z 期待値を訂正。
- 11×11レーンへの接続: なし（本項はW(3,q)の構造理論。標準11×11空盤・19 roots・
  二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・
  verdict不消費・新規WIN/LOSS行なし）。
