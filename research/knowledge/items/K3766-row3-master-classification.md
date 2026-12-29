---
id: K3766
title: "Row_3 (c=3) マスター分類定理 (全称証明): 任意の組成 X (s≥1 stones, k parts, n=max, B=s+k−1, σ=s mod 2, t=2n−B) に対し Row_3(X,·)=H(y+B−3,X,y) は k=1 特別形 4種・k=2 は t≥3→P(t) と t∈{2,1,0,−1}・(1,1) 特別形・k≥3 (X≠(1,1,1)) は P(t+2) (τ₃:=t+2)・(1,1,1) は P(1) で完全決定される。系として C={t<0∧τ₂<0} 内では Row_3 = P(t+2) (t∈{−1,−2}) / all-σ (t≤−3) が t のみで決まり (K3764 R2 の全称化)、C 内 d≥3 ⟺ t≤−3"
kind: proposition
status: proved
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - closed-form
  - universal-proof
aliases:
  - Row_3 master classification
  - third-row closed form
  - tau_3 law
relations:
  - type: proves
    target: K3764
    note: K3764 の R2 (C クラス内 Row_3 = P(t+2)/all-σ が t のみで決まる) を有限センサス s≤19 から全称証明へ昇格。K3764 の R3/R4/タワー部分は有限計算のまま
  - type: extends
    target: K3763
    note: Row_2 閉形式 (τ₂ = s−k−2n+4) に続き第3行の閉形式を確定。τ₃ = t+2 = 2n−s−k+3 で、τ₂+τ₃ = 7−2k により接続
  - type: depends_on
    target: K3762
    note: 系 (C 内 d≥3 ⟺ t≤−3) の d≥1 ⟺ t<0 側。定理本体は (s,y) 辞書式強帰納で自己完結
  - type: depends_on
    target: K3763
    note: 系の d≥2 ⟺ t<0∧τ₂<0 側
  - type: related
    target: K3759
    note: 検証層 X3/X4/X7 の有限窓認証 (y≤2s+1 境界) の根拠として使用
  - type: related
    target: K3767
    note: 同じ C クラスの次行 Row_4 all-σ 予想は本定理の系 (d≥3 ⟺ t≤−3) の延長線上
artifacts:
  - path: research/experiments/row3-xcheck-0910z-20261229/NOTES.md
    role: notes
    note: 定理の全文証明 (強帰納法・子分類 U/D/R・全ケース表)・provenance 調査・系
  - path: research/experiments/row3-xcheck-0910z-20261229/verify_row3_xcheck.py
    role: verifier
    note: 独立検証層 X0-X11 (pin・クロス実装・全組成・families・random・C-class・TAMPER・provenance・Row_4 census・実現可能性不変量)
  - path: research/experiments/row3-xcheck-0910z-20261229/output/verify_row3_xcheck.txt
    role: output
  - path: research/experiments/row3-xcheck-0910z-20261229/law_mine.py
    role: verifier
    note: 公表 docstring のみから独立再実装したマスター法則
  - path: research/experiments/row3-xcheck-0910z-20261229/engine_ref.py
    role: engine
  - path: research/experiments/row3-xcheck-0910z-20261229/engine_mine.py
    role: engine
  - path: research/experiments/row3-xcheck-0910z-20261229/rowengine_mine.py
    role: engine
  - path: research/experiments/row3-xcheck-0910z-20261229/MANIFEST-sha256
    role: manifest
  - path: research/experiments/row3-master-0915z-20261229/engine.py
    role: engine
    note: 0915z レーンの一次キット (定理 docstring・ALL-PASS 出力・Row_4 census 592 組成)。キットの NOTES.md (証明) はセッション喪失で未公表。on-main の verify_row3.py は無効 UTF-8 バイト + 未定義参照を含む破損リビジョンで、MANIFEST pin (sha256 c9573837…) の実行可能な原本と異なる (出力が原本の実行を証明)。詳細は xcheck kit NOTES.md §0/X9
experiment: research/experiments/row3-xcheck-0910z-20261229/
---

# K3766: Row_3 (c=3) マスター分類定理 (全称証明)

**スコープ**: pinned engine model 447f639d セマンティクス内。
Row_c(X,y) = H(y+B(X)−c, X, y)、B(X) = s+k−1、σ = s mod 2、t = 2n−B、n = max(X)。
P(τ,σ,·): τ<0 → 定数 σ、τ≥0 → y<τ で 1−σ、y=τ で 2、y>τ で σ。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全称)

任意の空でない組成 X に対し、Row_3(X,·) は次で完全決定される:

- **k=1** X=(n): n≥4 → P(n) [=P(t)]。(1,): [1,1,0,2,1,…]、(2,): [0,0,2,0,…]、
  (3,): [0,2,0,2,1,…]
- **k=2** X=(a,b), a≥b, t=a−b−1: t≥3 → P(t)。t=2 → [2, 1−σ, 2, σ, σ, …]。
  t=1 → [σ, 2, σ, σ, …]。t≤0, X≠(1,1) → all-σ。(1,1) → [0, 2, 0, 0, …]
- **k≥3**, X≠(1,1,1): **P(t+2)** (τ₃ := t+2、t+2<0 は all-σ)
- **(1,1,1)**: P(1)

## 証明

0910z xcheck kit の NOTES.md §2-§3 に全文。構造:

1. **c 不変性と子分類**: 全ての子は s−1 石なので (s, −y) 辞書式強帰納で
   帰納法は停止する。子は 3 種: U (unique-max stone、t_c=t−1)、
   D (dup-max / non-max stone、t_c=t+1)、R (removal of 1、k_c=k−1、
   t_c=t+2、y+1 評価)。k_c≥3 の子は IH により P(t_c+2)。
2. **k=1**: (1,)(2,)(3,) 特別形の直接計算、(4,) 直接、n≥5 は
   子 (n−1) の P(n−1, 1−σ) から mex 計算で P(n, σ) が閉じる帰納。
3. **k=2**: t≥3 を b≥2/b=1 × t≥4/t=3 に、t∈{2,1,0,−1} を b≥2/b=1 に、
   (1,1) を直接。全ケースで子 (k=1 則・k=2 則の t−1/t+1 シフト) と
   toggle の mex が主張値に閉じる。
4. **k=3**: (n,m,1) を t∈{≥1, 0, −1, −2} と (n,n,1) (t=−3)、(n,1,1) を
   n=2,3,4,≥5、all≥2 を unique-max/dup-max、(1,1,1) に分割。
   各ケースの選択肢集合の y 領域別 mex を表で確認。
5. **k≥4**: 子の存在組合せ (UDR/UD/UR、DR/D/R-only、(1,1,1,1)) 別に
   領域表で確認。t≤−3 では (t=−3, y=0) の D/R しきい値直撃セルのみ
   mex=σ、他は all-σ。
6. **実現可能性不変量** (k=2 → t≥−1、dup-max k≥3 → t≤3−2k、C → k≥3、
   U-child=(1,1,1) は (2,1,1) のみ等) は全組成 s≤40 で機械検証 (X11)。

証明は手書き (NOTES.md)。機械検証は law↔engine の一致 (下記) であり
証明チェッカーではない: 機械層の役割は「法則の記述がエンジンと一致する
正しい対象であること」の独立確認と、証明で使う実現可能性不変量の検証。

## 系 (すべて上の証明から従う)

1. **K3764 R2 の全称化**: C = {t<0 ∧ τ₂<0} は k≥3 を強制する
   (k=1 は t=n≥1、k=2 は t<0 なら τ₂=b−a+2>0 のため)。よって C 内では
   Row_3 = P(t+2): t∈{−1,−2} は P(1)/P(0)、t≤−3 は all-σ。
   K3764 の s≤19 センサス R2 が全称定理に昇格し、U2 の Row_3 側が close。
2. **C 内 d≥3 ⟺ t≤−3**: d≥1 ⟺ t<0 (K3762)、d≥2 ⟺ τ₂<0 (K3763) と
   合わせ、d の切り替わりが (t, τ₂) の符号で完全に決まる。
3. τ₃ = t+2 = 2n−s−k+3 と τ₂ = s−k−2n+4 は τ₂+τ₃ = 7−2k で接続。

## 検証 (二重・独立)

- 0915z レーンキット (row3-master-0915z-20261229): 全組成 s≤16/y≤50
  (914 組成 46,614 セル) + s≤12/y≤40 vs 生エンジン + families +
  random 300 + TAMPER 4/4、ALL-PASS 出力は git blob 46031e0d… で
  byte-exact 公表済み (on-main の verify_row3.py 自体は破損リビジョン
  だが、出力が原本の正常実行を証明する)。
- 0910z xcheckキット (本項の experiment): 法則を公表 docstring のみから
  独立再実装し、エンジンも独立実装 2 系統でクロス検証。
  X3: 全組成 s≤17/y≤60 (1,211 組成 73,871 セル)、X4: 全組成 s≤13/y≤40
  vs 生エンジン (15,252 セル、0915z の s≤12 を超過)、X5 families、
  X6 random s≤30、X7 C-class s≤19/y≤80、X8 TAMPER 5/5、
  X11 実現可能性不変量 全組成 s≤40。全層 PASS (output 参照)。

## 限界・未解決

- Row_4 以降の行は本定理の管轄外。K3767 (Row_4 all-σ 予想) は有限センサスのまま。
- K3764 U1 (d≢3 mod 4 の全称化) の d=3 不可能性側は C 内 t≤−3 ⟹
  Row_3 all-σ と Row_4 all-σ の両方を要し、Row_4 側が未証明。
- 証明の形式化 (Lean 等) は未実施。手書き証明 + 二重機械検証の状態。

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・scheduled task)。
