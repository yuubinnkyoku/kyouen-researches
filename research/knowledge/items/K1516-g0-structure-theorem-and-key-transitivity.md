---
id: K1516
title: "G0構造定理 P0 = K ⋊ L（全素数冪q・標数非依存・構成的）とP1–P6全key内推移性の全称証明: N=P0を偶数qも含めて閉包（K1511課題(b)解決）、「⟨τ_e0,τ_e2⟩≅SL(2,q)」はq=p^k(k≥2)で偽（語の成分はF_pに留まる、q=4で|⟨τ_e0,τ_e2⟩|=6≠60を実機発見）という修正、軌道数公式q+4/2q+3と全keyサイズ閉形式の全称定理化（K1507課題(a)解決）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: []
relations:
  - {type: extends, target: K1511, note: "K1511の未解決ケース(b)「偶数qの構成的証明」を閉じる。w49はK1511/w47のSL(2,q)生成主張を修正: ⟨τ_e0,τ_e2⟩=⟨E12(1),E21(1)⟩の語はすべてF_p成分に留まり、q=p^k(k≥2)ではSL(2,p)部分しか生成しない（q=4で|L'|=6≠60、BFS実測）。代わりにLをSL(2,q)のfull liftと定義し、全ての初等行列E12(a),E21(b)のliftがτ-語であることを全a,b∈F_qで直接構成（p=2: Frobenius x↦x²の全単射でE12(a)=τ_{(s,0,0,0)}, s²=a、E21(a)=τ_{(0,0,s,0)}; p奇: 平方差 E12(a)=τ_{(t1,0,0,0)}τ_{(t2,0,0,0)}⁻¹, t2²−t1²=a、E21同様）+古典的生成事実SL(2,q)=⟨E12,E21⟩でL≤N。これでN=P0=K⋊L、|G0|=q⁴(q²−1)が全素数冪q・標数非依存で構成的に証明される（|P0|はSp(4,q)の古典的位数と非零ベクトル上の推移性から引用）。K1511がq≤5で実施していた4生成子N-BFSは非素数qでは不十分だったことも記録（w49はq≤5で全q³個のτ_u生成子によるフルBFSに置換）。"}
  - {type: extends, target: K1507, note: "K1507の未解決課題(a)「P3–P6 key内推移性の全称証明」を解決。P1–P6すべてのkeyについてκとliftLのみの語による明示構成（P1: κ(b↦∝e1)後l(a↦e2)、P2: Stab([e2])=κ(c0,0,x3)·l_{λ,n}でλ=x0/n=−x2、P3: l_{λ,0}のλ=t/x2スケーリングが必須（exact-e2安定化群は⟨e2,p0⟩を点別固定でt不変）、P4: λ=x0/s, n=−λx2/x0, x3=−t/s, c0=0、P5: κSendAtoE1後l(Mx'=(0,s'))、P6: t=γ/(a1b1)、順序交換でt↦−t）が全てのペアを正準ターゲットに送る。よって軌道数公式#keys=q+4（奇）/2q+3（偶）と全keyサイズ閉形式が全称定理化（閉形式の和はC(q³+q²+q,2)と一致、q≤13全census・q≤9全ペア構成検証・q=11..19はkey毎300対両順序サンプル）。補題: B(v,p0)=−v1により各ベクトルのa1座標はG0不変。"}
  - {type: depends_on, target: K1505, note: "設定・記法・A/B分類・P1–P6パターン定義はK1505/K1507に従う（V=F_q^4, B(u,w)=u0w2+u1w3−u2w0−u3w1, p0=e3, H={v1=0}, 射影点の正準化）。"}
  - {type: extended_by, target: K1521, note: "w50系: |G0|=q⁴(q²−1)とkeyサイズ閉形式のorbit-stabilizer直接帰結として、各keyの無秩序ペア安定化群位数閉形式（P1=q(q−1), P2=2q(q−1), P3=2q³, P4=q, P5=2q, P6coll=q(q²−1)奇q/2q(q²−1)偶q, P6nc=q奇q/2q偶q）と点安定化群位数が定まる。P1/P4ペアの交換要素非存在も全称証明（点軌道保存）。q=2..13全要素列挙で独立検証PASS。"}
artifacts:
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/w49-PROOF.md, role: proof, note: "補題1–12・定理1–2の完全証明。§0に偽だった生成主張の修正の記録、§4に機械検証範囲の開示（N-BFSはq≤5フル生成子、|P0|は古典的事実の引用、census q≤13全件/ constructions q≤9全件、repo check.py/build.py未実行）。"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/w49.js, role: verifier, note: "単一ファイル依存なし検証器。GF(2..19, 拡張体4/8/9/16)、体公理全三重検査、K群法則・σ_w公式・共役公式・K∩L=1・|L|全列挙・初等lift τ-語（全a,b）・KL半直積閉包・R1/R2/R3 κ-語・N-BFS（q≤5, 全q³生成子）・keycensus（q≤13全件）・P1–P6構成（q≤9全件、以降key毎300対両順序）。開発中に2つのGF算術バグを発見修正（多項式還元のmodPoly係数は符号反転が必要・char 3で可視、negは桁ごと）。"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/README.md, role: manifest, note: "kit manifest・結果サマリ・検証状況・定型開示"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q2.txt, role: output, note: "q=2 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q3.txt, role: output, note: "q=3 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q4.txt, role: output, note: "q=4 全検査PASS（|L|=60, |N|=3840, N-BFSフル生成子）"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q5.txt, role: output, note: "q=5 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q7.txt, role: output, note: "q=7 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q8.txt, role: output, note: "q=8 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q9.txt, role: output, note: "q=9 全検査PASS（GF(9)算術修正後）"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q11.txt, role: output, note: "q=11 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q13.txt, role: output, note: "q=13 全検査PASS（全census 2,828,631対）"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q16.txt, role: output, note: "q=16 全検査PASS（censusサンプリング35 key）"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q17.txt, role: output, note: "q=17 全検査PASS"}
  - {path: research/experiments/w49-g0-structure-and-key-transitivity-20261201/outputs/w49_q19.txt, role: output, note: "q=19 全検査PASS"}
---

# K1516: G0構造定理（全素数冪q）とP1–P6全key内推移性

## 命題

設定はK1505/K1507/K1511と同一: V=F_q^4, B(u,w)=u0w2+u1w3−u2w0−u3w1, p0=e3,
H=p0^⊥={v1=0}, N=⟨τ_u: u∈H⟩, G0=N, P0={g∈Sp(4,q): gp0=p0}（ベクトル安定化）,
X=⟨e0,e2⟩, Y=⟨e1,p0⟩。

1. **構造定理（全素数冪q・標数非依存）**: P0 = K ⋊ L。ただし
   K={κ(c0,c2,x3)}（e0↦e0+c0p0, e2↦e2+c2p0, e1↦e1−c2e0+c0e2+x3p0, p0↦p0,
   |K|=q³, 群法則 κ(p)κ(p')=κ(c0+c0', c2+c2', x3+x3'+c2c0'−c0c2')）,
   L={lift(M): M∈SL(2,q)}（X上でM、e1,p0を点別固定、|L|=q(q²−1)）。
   共役公式 l_M κ(c0,c2,x3) l_M⁻¹ = κ(M^{-T}(c0,c2), x3)、K∩L=1。
   K = ker(P0 → Sp(H/⟨p0⟩) ≅ SL(2,q))。
2. **N = P0 = K⋊L, |G0| = q⁴(q²−1)**（全素数冪q。K1511の奇素数冪制限を除去）。
3. **P1–P6全key内推移性**（全素数冪q）: 各key（pattern、P6ではcollinear flagと
   t-class {t,−t}, t=γ/(a1b1)）はG0軌道として既約。軌道数は q+4（奇）/2q+3（偶）、
   keyサイズ閉形式 P1=q³(q+1), P2=q³(q+1)/2, P3=q(q²−1)/2, P4=q³(q²−1),
   P5=q³(q²−1)/2, P6-coll=q³（奇）/q³/2（偶）, P6-nc=q³(q²−1)（奇）/q³(q²−1)/2（偶）。

## 対象範囲

全ての素数冪q（機械検証はq∈{2,3,4,5,7,8,9,11,13,16,17,19}）。標数2と奇標数の両方。
q=2,3は既存の全ペア走査と整合（keycensus再確認）。

## 現在の根拠

- 証明: w49-PROOF.md（補題1–12、定理1–2）。すべて構成的で、検証器w49.jsが同じ明示公式を数値検証。
- **修正（本項目の独立価値）**: 「L=⟨τ_e0,τ_e2⟩≅SL(2,q)」という作業仮説はq=p^k, k≥2で偽。
  τ_e0=lift E12(−1), τ_e2=lift E21(1) の語の行列成分はすべてF_pに留まるため
  ⟨τ_e0,τ_e2⟩⊂lift SL(2,p)（q=4で|L'|=6≠60をBFS実測）。正しい主張はLの定義をfull liftとし、
  初等行列liftのτ-語（p=2はFrobenius平方根、p奇は平方差）でL≤Nを示す。
  この修正はK1511系の証明で生成主張を使う箇所すべてに影響する可能性があり、
  K1511の証明自体は奇素数冪に対しては別経路（w47のcanonical W-transvection構成）で
  成り立つが、少数生成子によるN-BFSは素数qでしか正当化されない。
- 機械検証: 全qで体公理（全三重）・|K|・K群法則・σ_w=κ(w2,−w0,1)（全w）・|L|全列挙・
  共役公式・|K∩L|=1・初等lift τ-語（全a,b）・KL半直積閉包・全τ_uのsympplectic性とp0固定
  （全u∈H）・R1/R2/R3語・keycensus・構成検証がPASS。
- N-BFS: q≤5は全q³個の生成子で|N|=q⁴(q²−1)・K⊆N・L⊆Nが完全一致。

## 限界・開示

- |P0|=q⁴(q²−1)は古典的な|Sp(4,q)|と非零ベクトル上の推移性の引用であり、本kitでは機械証明しない。
- N-BFSはq≤5のみ（フル生成子）。q≥7のN=P0は語の証明（補題4/5）+古典的位数に依存。
- keycensusはq≤13全件、q∈{16,17,19}はkey発見サンプリングのみ。
- 構成検証はq≤9全件（両順序）、q∈{11,13,16,17,19}はkey毎300対両順序サンプル。
- repoのcheck.py/build.pyは本sandboxで未実行（repo未clone）。w49.jsは依存なし単一ファイル。
- 11×11標準盤・19 roots・二石root {60,27}・第三手 {100,108} の全closure classは全時点UNKNOWN。
  verdict不消費・k-chain測定なし。WIN行裁定はchain owner待ち。
