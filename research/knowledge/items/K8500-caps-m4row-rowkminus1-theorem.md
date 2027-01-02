---
id: K8500
title: "en_scan 最終行 (family row k−1) の全称閉形式定理: P_{k−1}(a)=3k^k(a−5)・S_{k−1}(a)=3(k−1)^k(a−5) (k≥3, a≥k+1)、tie 恒等式 t_{k−1,0}=t_{k−1,1}=((k−1)/k)^k が全 base で base-free 値として導出され base 不変性の機構が確定、行 k−1 の失敗集合が N≤a0(k)−k−1=NEXP−1・初回パスが全 base で NEXP=a0(k)−k・count 正確に 3 と全称決定 (no-tie 補題: k^(M−1)=(k−1)^M は k≥3 で整数解なし)、出版済み THRESH-FLIP 定義が行 k−1 反転対そのものと再解釈され a0(k) は単一条件 min{A: k^(A−1)>(k−1)^A} に簡約、NumL 先頭係数法則 (x^a 係数 0・x^{a−1} 係数 3t^a(a−5)・lead(Q_t)=3t^t(a−5)) が e_1 簿記で全称証明され K8496 F3・K8494 行 k−1 exit=NEXP・K8497/K8498/K8499 の base 不変性が一括して定理の系として説明"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, universal-theorem, tie-identity, closed-form]
aliases: [row k-1 closed-form theorem, row k-1 tie identity universal, lead law NumL, THRESH-FLIP reinterpretation, a0 one-condition form]
relations:
  - type: depends_on
    target: K8423
    note: "T-FACTOR 割り算の全称完全性 (DIV-UNIV: 全 a≥2, 1≤t≤a−1) を前提として lead(Q_t)=3t^t(a−5) を導出。キット内で grid 上に再検証"
  - type: depends_on
    target: K8406
    note: "NumL/W の出版定義 (6項分子・t·x−m 積) が Lemma A の対象。独立構成と blob-SHA 固定出版エンジンで 662 grid 点 0 不一致"
  - type: generalizes
    target: K8496
    note: "F3 tie 恒等式 (8/8 kits の有限観測) を全 k≥3・全 base B≥6 へ全称化し、値が base-free な ((k−1)/k)^k である理由 (両族が共通根 a=5 の線形族で S=μ_k·P) を確定。next-candidate #1 を閉じた"
  - type: generalizes
    target: K8494
    note: "解剖観測「行 k−1 exit=NEXP (8/8 kits)」を全称化: 失敗集合 N≤a0(k)−k−1・初回パス NEXP=a0(k)−k・全 base で count 正確に 3"
  - type: related
    target: K8490
    note: "単一スカラー閾値モデル r(N)=k^(N−1)/(k−1)^N の行 k−1 側の失敗判定が k^(N+k−1)<(k−1)^(N+k) と同値であることが C3 の実質"
  - type: related
    target: K8491
    note: "a0−k 初回パス則の行 k−1 側が全称証明された (表レベルの初回パス則は未主張・他行の閾値≤μ_k が次候補)"
  - type: related
    target: K8497
    note: "k=36/37 の base 不変性観測が C1 (tie 値の base-free 性) で説明された"
  - type: related
    target: K8498
    note: "k=38 の 11-base tie 不変性が C1 の有限实例と確定"
  - type: related
    target: K8499
    note: "k=39 の 15/15 base tie 不変性が C1 の有限实例と確定"
artifacts:
  - path: research/experiments/caps-m4row-rowkminus1-theorem-20270102/scripts/rowkminus1_theorem.py
    role: verifier
    note: "自己完結 fail-closed 検証器 (P0 出所: t35 script と K8494 解剖 json の blob SHA 固定 + 出版エンジン回帰・G1 Lemma A 662 grid 点独立構成・G2 閉形式 783 点 k=3..45・G3 Newton 行+tie 値+base スイープ k=28..45・G4 失敗集合法則 2 経路+境界同値+no-tie+C5・G5 出版相互検証 (K8494 8/8・prelim k=41/44 literals)・G6 tamper 7/7 内部 + 外部 2 件、478353 チェック PASS・再実行バイト同一)"
  - path: research/experiments/caps-m4row-rowkminus1-theorem-20270102/output/rowkminus1_report.json
    role: data
    note: "記録された実行 (status PASS・478353 チェック・全 grid の一致記録)"
  - path: research/experiments/caps-m4row-rowkminus1-theorem-20270102/README.md
    role: certificate
    note: "手証明全文 (Lemma A の e_1 簿記・定理の s^{k−1} 抽出・no-tie gcd 補題・C4/C5 導出)・キット用法・限界"
---

## 命題 (すべて手証明つき全称主張; キットが grid 上で機械検証)

以下、caps m4 閾値プログラム (K8490 単一スカラーモデル) の en_scan
表における最終行 (family row k−1) について、k≥3・a≥k+1・base B≥6 の
**全整数**で成立する。

**Lemma A (先頭係数法則).** 出版済み NumL(a,t) (K8406) の x^a 係数は
4t^a−2t^a−2t^a=0 (次数は正確に a−1) で、x^{a−1} 係数は正確に
3·t^a·(a−5)。W(a,t)=Π_{m=0}^{a−t−1}(t·x−m) の次数は a−t・先頭
t^{a−t}。よって T-FACTOR 割り算 (K8423 DIV-UNIV により全 a≥2 で
完全) の商は **lead(Q_t)=3·t^t·(a−5)**。証明は e_1 簿記: 各項は
線形形式 t·x+b の積で x^{n−1} 係数は t^{n−1}·e_1(b)、
e_1(b1)=(a−4)t−a(a−1)/2・e_1(b3)=(a−1)t−a(a−1)/2・e_1(b5)=
−a(a−1)/2 と t2/t4/t6 の寄与 t(a−1) を合わせると括弧内は
4e_1(b1)−2e_1(b3)−2e_1(b5)+t(a−1)=3t(a−5)。

**定理 ROW-KMINUS1.** S 側慣行 (mult power = divisor = k−1) で
**P_{k−1}(a)=3k^k(a−5)・S_{k−1}(a)=3(k−1)^k(a−5)**。証明:
Q_k の s^{k−1} 係数は j=k−1 項のみから (P=lead(Q_k))、
R′_{k−1}=(s+1)·Σd_j(k−1)^{k−1−j}(a−k+1+s)^j の s^{k−1} 係数は
j=k−2 項のみからで (s+1) 因子により係数 1、S=(k−1)·lead(Q_{k−1})。

**系 C1 (tie 恒等式とその値).** 両族は共通根 a=5 の線形族で
S_{k−1}=μ_k·P_{k−1}、μ_k=((k−1)/k)^k。よって
**t_{k−1,0}=t_{k−1,1}=((k−1)/k)^k が全 base で同一の base-free 値**。
K8496 F3 (8/8)・K8498 (11/11)・K8499 (15/15)・全 prelim k=36..44
の観測が一括して系であり、base 不変性の機構が確定した。

**系 C2 (i=k−1 でのプレフィックスサポート).**
ncP[k−1]=[3k^k(B−5), 3k^k, 0,…,0]・ncS[k−1]=[3(k−1)^k(B−5),
3(k−1)^k, 0,…,0]: 非零位置は正確に 2 つ (非零則 (k+1)−i の
i=k−1 における全称实例)。

**系 C3 (失敗判定 + no-tie 補題).** 行 k−1 は
k^(N+k−1)<(k−1)^(N+k) のとき nbad=3 (j=0 が s_0≤0 規則で二重計上
+ j=1)、逆不等号で nbad=0。境界の等号 k^(M−1)=(k−1)^M は **k≥3
で整数解なし** (gcd(k,k−1)=1 から k^{M−1}|(k−1)^M が k^{M−1}=1、
つまり M=1<k+1 を強制)。よって 2 閾値位置は全 base で同一 N で
反転する。

**系 C4 (行 k−1 exit 法則 + THRESH-FLIP 再解釈).** 出版済み
THRESH-FLIP a0(k)=min{A: k^(A−2)≤(k−1)^(A−1) かつ (k−1)^A<k^(A−1)}
に M=N+k を代入すると cond1(a0) ⟺ N=a0−k−1 で失敗・
cond2(a0) ⟺ N=a0−k でパス。よって**行 k−1 の失敗集合は
N≤a0(k)−k−1=NEXP−1、初回パスは全 base B≥6 で NEXP=a0(k)−k、
失敗範囲全体で count 正確に 3**。出版 a0(k) 定義は行 k−1 の
反転対そのものである。K8494 解剖 (8/8 kits) と k=38..44 prelim の
terminal-3-run の終端 (=NEXP) と count 3 が全称化された
(run の開始側は他行依存で有限観測のまま)。

**系 C5 (a0 の単一条件形).** ψ(A)=k^(A−1)/(k−1)^A は
ψ(A+1)/ψ(A)=k/(k−1)>1 で厳密単調増加ゆえ、**a0(k)=min{A:
k^(A−1)>(k−1)^A}**: 第1条件は第2条件の最小性から自動的に従う。

## 検証

キット `caps-m4row-rowkminus1-theorem-20270102` (478353 チェック、
status PASS、~1m45s、再実行バイト同一、tamper 7/7 内部 + 外部
2 件とも P0 で exit 1・復帰後バイト同一)。G1: 独立全長 NumL 構成 vs
blob-SHA 固定出版エンジン、662 grid 点 0 不一致 (x^a 相殺・e_1
公式の直接和検算・括弧恒等式を含む)。G2: 閉形式と抽出恒等式
(P=lead(Q_k)・S=(k−1)·lead(Q_{k−1})) 783 点 (k=3..45)。G3: Newton
行・tie 値 ((k−1)/k)^k・base スイープ (canonical a0−2 に
89/100/a0−17/a0+13/a0+28/200、k=28..45)。G4: 失敗集合法則を
(k,N) ごとに閉形式経路と Newton 行直接評価の 2 経路で
(N=55..NEXP)、境界同値・no-tie 機械検査・C5 を含む。G5: 出版相互
検証 (K8494 解剖 json 8/8 kits の行 k−1 exit=NEXP=a0(k)−k、
prelim literals k=41 run [105,109]・k=44 run [117,120] がともに
NEXP−1 終端・count 3)。数値: a0(k) は出版系列 (…,156,160,165,170)
と一致。

## 限界

- 全称主張は手証明による。キットは記録 grid 上の機械検証であり、
  grid 外の機械検証を主張しない。T-FACTOR 完全性の全称部分は
  K8423 (proved) に依存し grid 上で再検証した。
- **表レベルの初回パス法則 (全行が NEXP でパス) は未主張**: 行 k−1
  側のみ全称。「他の全行の閾値が μ_k 以下」が表則を全称証明する
  次候補。terminal-run の開始 (最後から2番目の行の exit) も有限
  観測のまま。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
  生成領域の再生成は統合時に延期。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
