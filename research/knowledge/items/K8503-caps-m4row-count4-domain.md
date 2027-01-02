---
id: K8503
title: "行 k−2 の count-4 法則の厳密な成立域 (K8501 の残差を閉じる): count が失敗範囲全体で正確に 4 になるのは h_k(B)=S_{k−2}(B)−r(N2(k)−1)·P_{k−2}(B)>0 のとき、かつそのときに限る (行符号条件 ncP[k−2][0..2]>0 のもと)。h_k は K8501 C1 の交差から正のリードを持つ2次式なので凸、B1(k) を k ごとの唯一の定義域内符号変化として count-4 は全 base B≥B1(k) で成立し k+1≤B<B1(k) で崩れる。B1(k)=k+1 (全域成立) は k=5..45 のうち例外 {6:13, 9:44, 14:64, 17:28, 18:149, 23:702, 24:43, 28:64, 31:40, 33:68, 35:61, 40:52, 44:98} 以外の全 k (最大 702 at k=23、単調性なし)。よって「canonical base a0(k)−2 で count-4」は k=5..45 のうちちょうど k=6,9,14,18,23 の5件で失敗し (失敗範囲最上位 N=N2−1 の count は 1,1,2,1,1)、K8501 G7 の 18/18 (k=28..45) は B1(k)≤a0(k)−2 が成り立つ k 範囲の観測だったと確定。exit=N2 は canonical base で k=5..45 全41件に拡大 (K8501 G7 の 18/18 から)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-model, count-law, exit-law, universal-theorem]
aliases: [count-4 domain, B1 threshold table, canonical count-4 census, five canonical count-4 counterexamples]
relations:
  - type: depends_on
    target: K8501
    note: "P/S 閉形式・N2(k)・C1 交差 (r(N2−1)<t_2 が h の正のリード)・C3 支配・no-tie を前提。K8501 C5 が未解決として残した t_0≥r(N2−1) の符号解析を B1(k) として完遂"
  - type: depends_on
    target: K8500
    note: "a0(k) の単一条件形 (C5) を canonical base 定義に使用"
  - type: generalizes
    target: K8494
    note: "解剖の count 観測の行 k−2 側: count-4 が base・k 依存であることを初めて反例つきで確定し、成立域を B1(k) で特徴づけ"
  - type: related
    target: K8491
    note: "表レベル初回パス法則への道: 行 k−2 の count 構造が base によらず exit=N2 で確定した (count の値は B≥B1(k) でのみ 4)"
  - type: related
    target: K8493
    note: "キット P0 は t35 エンジンの blob ピピンを再使用 (環境リセット後の再取得で blob SHA 再検証済み)"
artifacts:
  - path: research/experiments/caps-m4row-count4-domain-20270102/scripts/count4_domain.py
    role: verifier
    note: "fail-closed 検証器 (P0 出所 blob 固定・G1 h リード正性 k=5..45 + α の2階差クロスチェック・G2 B1(k) 符号構造 (単一符号変化・正の定数2階差・B1 以降単調増)・G3 all4⟺h(B)>0 の同値と exit==N2 を k=5..45 × ~6 base (canonical・B1−1・B1・B1+1・B1+5・k+13・2k+30) でエンジン直接評価・ncP[k−2][0..2]>0 の符号条件・G4 5件の反例と top count 1,1,2,1,1・G5 K8501 G7 範囲 (k=28..45 18/18) の独立再現・G6 tamper 4/4、205213 チェック PASS・再実行バイト同一)"
  - path: research/experiments/caps-m4row-count4-domain-20270102/output/count4_domain_report.json
    role: data
    note: "記録された実行 (status PASS・B1 表 k=5..45・census・5反例の top counts)"
  - path: research/experiments/caps-m4row-count4-domain-20270102/README.md
    role: certificate
    note: "C6 の手証明 (nbad の3項分解・r 単調性で N2−1 が binding・h>0 との同値・凸性による B1 以降全 base 成立)・B1 表・watch items (k≥46 で B1(k)>a0(k)−2 なら canonical 表の行 k−2 の count が 4 未満になるという反証可能予測)"
---

## 命題

**C6 (count-4 成立域; k ごとに B について全称).** k≥5 を固定し、
行 k−2 の符号条件 (ncP[k−2][j]>0, j=0,1,2) が満たされる base で

- 行 k−2 が失敗範囲 [1, N2(k)−1] 全体で count 正確に 4
  ⟺ h_k(B) = S_{k−2}(B) − r(N2(k)−1)·P_{k−2}(B) > 0。

nbad = [r≤t_0]+[r<t_1]+[r<t_2] で r は厳密単調増加ゆえ binding は
N=N2−1。h_k は2次式でリード α_S − r·α_P = 2α_P(t_2−r) > 0 (K8501 C1
の交差)、よって凸。キットが各 k で「単一の定義域内符号変化 B1(k)・
正の定数2階差・B1 以降の厳密単調増」を検証するので、count-4 は
**全 base B ≥ B1(k) で成立**し、k+1 ≤ B < B1(k) では崩れる (最上位
N=N2−1 の count が 1/2/3 に低下)。

**B1 表 (k=5..45).** B1(k)=k+1 (定義域全体で成立) は例外
{6:13, 9:44, 14:64, 17:28, 18:149, 23:702, 24:43, 28:64, 31:40,
33:68, 35:61, 40:52, 44:98} 以外の全 k。最大 702 (k=23)。k に関する
単調性・パターンは現在のところない。

**C7 (exit 法則の拡大).** canonical base a0(k)−2 で行 k−2 の exit は
k=5..45 全41件で N2(k) と一致 (K8501 G7 の k=28..45 18/18 から拡大)。
他の全 probed base でも exit==N2 (機械検証)。全称証明は K8501 C5 の
まま (支配域)。小 k の canonical base が B0(k) 未満の場合 (k=5) も
含めた機械事実として記録。

**C8 (canonical count-4 census).** canonical base での count-4 は
k=5..45 のうちちょうど **k=6,9,14,18,23 の5件で失敗** (失敗範囲最上位
の count は 1,1,2,1,1)。5件は B1(k)>a0(k)−2 となる k と正確に一致。
K8501 G7 の「canonical base で count 正確に 4 (18/18)」は
B1(k)≤a0(k)−2 が成り立つ k 範囲の観測であり、一般法則ではないことが
確定した。count-2 (k=14) は t_0<r(N2−1)<t_1、count-1 (k=6,9,18,23) は
t_1≤r(N2−1)<t_2。

## 検証

キット `caps-m4row-count4-domain-20270102` (205213 チェック、PASS、
再実行バイト同一、tamper 4/4)。G3 の同値検証は k=5..45 の各 k で
~6 base (canonical・B1 近傍・k+13・2k+30) をエンジン直接評価 (完全
分数演算)。

## 反証可能な watch items

- k≥46: B1(k)>a0(k)−2 なら canonical 表の行 k−2 の失敗範囲最上位の
  count が 4 未満になる (最初の検査対象は k=46 表の行 44)。B1 系列は
  不規則 (k=23 で 702) なので現実的なリスク。
- B1(k) の k に関する全称的上界は未解決。

## 限界

- C6 の B1(k) は k ごとの機械計算 (単一符号変化・凸性は k=5..45 で
  検証)。リード正性のみが全称 (K8501 C1 から)。B1(k) の k 全称扱いは
  していない。
- count-4 の同値は行符号条件 ncP[k−2][0..2]>0 のもと (probed base
  全てで機械検証済み)。
- check.py/build.py は PC 到達不能のため未実行 (出版時点)。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
