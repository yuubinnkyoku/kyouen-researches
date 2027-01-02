---
id: K8507
title: "en_scan 最終から4番目の行 (family row k−4) の stage-1 全称閉形式定理: 第4先頭係数法則 (Lemma D: x^{t−4} 係数 c_{t−4}(a)=t^{t−3}(t−1)(t−2)(t−3)(−4a^4+16ta^3−2(9t^2+11t−10)a^2+(9t^3+19t^2+4t−24)a−(57t^3−419t^2+1378t−1592))/48、a の4次) と抽出恒等式 ROW-KMINUS4 (P_{k−4}・S_{k−4} とも a の4次、k≥6・a≥k+1、一般パターン P_{k−m}=Σ_{j=k−m}^{k−1}C(j,k−m)(k−1)^{k−1−j}(a−k+1)^{j−k+m}c_j の m=4 実例)、top 閾値 t_{k−4,4}=3(k−1)^{k−1}(k−4)/(k^{k−3}(3k^3+k^2+k+1)) が base-free かつ全 k≥6 で μ_k 未満 (10k^3>1)、サポート則 {0,1,2,3,4} 全 base・ncP[0..4]>0、支配構造 t_4>t_3⟺k≥9 が base-free (Wronskian 類似 ncS[4]ncP[3]−ncS[3]ncP[4]=(k−1)^{k+1}k^{k−3}(k−2)^2(k−3)^2·G(k)、G(k)=3k^4−12k^3−100k^2−103k−118、根は (8,9) に単一・G′>0 for k≥8)、k=6,7,8 は逆順 (t_3>t_4)、4行階段 t_{k−4,4}<t_{k−3,3}<t_{k−2,2}<μ_k (14k^3+8k^2+14k+15>0) で閾値交差順 N4*≤N3≤N2≤NEXP が4最深行に全称、no-tie 補題 (k^{N+k−4}(3k^3+k^2+k+1)=3(k−4)(k−1)^{N+k−1} は整数解なし、A=3k^3+k^2+k+1 の3分割エンジン A−1=k(3k^2+k+1)・A−6=(k−1)(3k^2+4k+5)・A−213=(k−4)(3k^2+13k+53) による v_p 全ケース手証明: k と k−1 の奇素数は全て3、k 奇は v_3 矛盾、k 偶は k−1=3^d から 3|k なら k=2、そうでなければ 2^a−3^d=1 は mod 8 で矛盾。K8505 D4 より簡潔で 2^α エンドゲームも 71 コインシデンスも不要)、N4* 表 k=6..45 記録"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, universal-theorem, closed-form, dominance, staircase]
aliases: [row k-4 closed-form theorem, Lemma D fourth lead law, row k-4 dominance, four-row staircase, N4star threshold crossing]
relations:
  - type: depends_on
    target: K8505
    note: "Lemma C (x^{t−3} 係数)・抽出の枠組み・Taylor 法・階段の既刊段 (t_{k−3,3}<t_{k−2,2}<μ_k) を前提。ROW-KMINUS4 の抽出は c_{k−4}..c_{k−1} (Q_k) と d_{k−5}..d_{k−2} (Q_{k−1}) を Lemma A/B/C/D で組み合わせる"
  - type: depends_on
    target: K8501
    note: "Lemma B (x^{t−2} 係数) と行 k−2 の枠組み"
  - type: depends_on
    target: K8500
    note: "Lemma A (lead(Q_t)=3t^t(a−5)) が c_{k−1}・d_{k−2} スロットを供給"
  - type: generalizes
    target: K8494
    note: "解剖の行 k−4 側の閉形式化 (stage-1)。N4*(28)=61 は出版 N3(28)=62 の1步下で階段と整合"
  - type: related
    target: K8503
    note: "count ドメイン対比: 行 k−4 の count-6 ドメイン (4次 h4_k(B)) は stage-2 候補"
  - type: related
    target: K8506
    note: "行 k−3 count-5 ドメインの行 k−4 類似は未着手 (B0inc4 鎖表とともに stage-2)"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus4-theorem-20270102/scripts/rowkminus4_theorem.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・G1 Lemma D 246 grid 点・G2 抽出 160 点・G3 サポート {0..4}+ncP>0+t4 base-free+μ_k・G4 ε_P/ε_S/e3P/e3S 閉形式照合+Wronskian 類似恒等式+両方向支配符号・G5 4行階段 k=6..59 と多項式符号・G6 no-tie 手証明の機械エコー (3分割エンジン+広域掃引 k=6..45×N=1..200)+N4* 表・G7 tamper 7/7、19261 チェック PASS・再実行バイト同一・約2秒)"
  - path: research/experiments/caps-m4row-rowkminus4-theorem-20270102/output/rowkminus4_report.json
    role: data
    note: "記録された実行 (status PASS・N4* 表 k=6..45・閉形式表)"
  - path: research/experiments/caps-m4row-rowkminus4-theorem-20270102/README.md
    role: certificate
    note: "手証明 (D1' 10k^3>1・D6' 14k^3+8k^2+14k+15>0・D3' G(k) と根位置 (8,9)・G′>0 for k≥8) と機械範囲の明示的区別、stage-2 候補 (exit 法則・no-tie 手証明・B0inc4・count-6 ドメイン・完全 Taylor 表) と限界の明示"
---

## 定理連鎖 (stage-1)

**Lemma D (第4先頭係数法則).** t≥4, a≥t+1 に対し T-FACTOR 商 Q_t(a,x) の
x^{t−4} 係数は c_{t−4}(a) = t^{t−3}(t−1)(t−2)(t−3)(−4a^4+16ta^3
−2(9t^2+11t−10)a^2+(9t^3+19t^2+4t−24)a−(57t^3−419t^2+1378t−1592))/48
(a の4次)。sympy 補間 + 246 grid 点の独立検証 (Lemma B/C と同じ証拠構造)。

**ROW-KMINUS4 (抽出).** k≥6, a≥k+1: P_{k−4} は (k−1)^3 c_{k−4} +
(k−1)^2(k−3)(a−k+1) c_{k−3} + (k−1)C(k−2,2)(a−k+1)^2 c_{k−2} +
C(k−1,3)(a−k+1)^3 c_{k−1}、S_{k−4} は (k−1)^4 d_{k−5} +
(k−1)^3(1+(k−4)(a−k+1)) d_{k−4} + (k−1)^2(a−k+1)((k−3)+C(k−3,2)(a−k+1))
d_{k−3} + (k−1)(a−k+1)^2(C(k−2,2)+C(k−2,3)(a−k+1)) d_{k−2}。一般パターン
P_{k−m}=Σ_{j=k−m}^{k−1}C(j,k−m)(k−1)^{k−1−j}(a−k+1)^{j−k+m}c_j の
m=4 実例 (m≤4 で観測、一般 m は未証明の次課題)。160 点検証。

**D1'.** t_{k−4,4} = 3(k−1)^{k−1}(k−4)/(k^{k−3}(3k^3+k^2+k+1)) は
base-free (4次族の Newton 位置4 は 24·e4) で、全 k≥6 で μ_k 未満
(3k^3(k−4)<(k−1)(3k^3+k^2+k+1) ⟺ 10k^3>1)。

**D2'.** サポートは全 base で {0,1,2,3,4}、ncP[0..4]>0 (240 点)。
サポート則の機械実例は i=k−1..k−4 の4行に。

**D3' (支配, base-free).** t_4>t_3 ⟺ G(k)=3k^4−12k^3−100k^2−103k−118>0。
ncS[4]ncP[3]−ncS[3]ncP[4] の B 項は相殺して 144(e4S·e3P−e3S·e4P) となり、
閉形式 (ε_P=k^{k−3}(k−1)(k−2)(k−3)(3k^3+k^2+k+1)/12、
ε_S=(k−1)^{k−1}(k−1)(k−2)(k−3)(k−4)/4、e3P=−k^k(k−1)(k−2)(k−3)(k+9)/4、
e3S=−(k−1)^{k−2}(k−3)(k−2)(k−1)^2(3k^2+15k−118)/12) を代入すると
完全因数分解して (k−1)^{k+1}k^{k−3}(k−2)^2(k−3)^2·G(k)。G(8)=−1198、
G(9)=1790、G′>0 for k≥8 (G″>0 for k≥7) なので根は (8,9) に単一。
よって t_4>t_3 ⟺ k≥9、k=6,7,8 は逆順。行 k−3 の「t_3>t_2 ⟺ k≥6」
(K8505 D3) と同型で逆転窓が1行深いごとに1つ遅れる構造観測
(m≥5 は予想として記録)。

**D6' (4行階段).** t_{k−4,4}<t_{k−3,3}<t_{k−2,2}<μ_k が全 k≥6
(新段は 3k(k−4)(5k^2+2k+2)<5(k−3)(3k^3+k^2+k+1) ⟺
14k^3+8k^2+14k+15>0、残りは K8505 D6・K8501 C1)。よって閾値交差順
N4*(k)≤N3(k)≤N2(k)≤NEXP(k) は4最深行に全称。

**D4' (no-tie・手証明 全ケース).** k^{N+k−4}(3k^3+k^2+k+1)=3(k−4)(k−1)^{N+k−1}
に整数解なし (k≥6, N≥1)。A=3k^3+k^2+k+1 として A−1=k(3k^2+k+1)・
A−6=(k−1)(3k^2+4k+5)・A−213=(k−4)(3k^2+13k+53) の3多項式分割エンジン:
(i) 奇素数 p≥5 が k を割る → v_p(LHS)≥3>0=v_p(RHS)、(ii) 奇素数 p≥5 が
k−1 を割る → v_p(RHS)≥k>0=v_p(LHS)。よって k と k−1 の奇素数は全て3。
k 奇 → k=3^b で v_3(LHS)≥12>1=v_3(RHS)。k 偶 → k−1=3^d、3|k なら d=0
で k=2<6、そうでなければ k=2^a で 2^a−3^d=1 は mod 8 で矛盾
(3^d mod 8 ∈ {1,3} ≠ 7)。K8505 D4 より簡潔 (2^α v_2 エンドゲーム不要・
A≡213 mod (k−4) の 71 コインシデンスケースにも入らない)。機械エコー:
3エンジンの k=6..45 grid 検証 + 広域掃引 k=6..45×N=1..200 (解0) +
N4* 近傍窓。

## 限界 (過大主張なし)

- 行 k−4 の exit 法則 (exit=N4*) は未主張: 増加鎖表 B0inc4 (t_3<t_4 は
  k=6,7,8 で失敗する新小 k レジーム) と count-6 ドメイン (4次 h4_k(B))
  の2点が stage-2 候補 (no-tie は今回証明済み)。
- 完全 Taylor 表 (e2/e1/e0) は未実施 (e4・e3 のみ、D1'・D3' に必要な分)。
- 11×11 は UNKNOWN のまま、verdicts 不消費。check.py/build.py は
  PC 到達不能のため未実行。
