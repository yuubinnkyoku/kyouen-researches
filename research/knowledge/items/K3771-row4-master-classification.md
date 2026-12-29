---
id: K3771
title: "Row_4 (c=4) マスター分類定理 (全称証明、スコープ k≤6): 任意の組成 X (ピル数 k≤6、任意ピルサイズ) に対し Row_4(X,·)=H(y+B(X)−4,X,y) は完全に決定される。k=1 は 4 特別形 + n≥5 AS、k=2 は d=a−b による 6 分岐 (d≥5 AS / d=4 F3 / d=3 F2 / d=2 P(4) / d=1 2分岐 / d=0 3分岐)、k=3 は τ=C−t (C=−1 if o=0 else +1) の P/E/D/AS 階段と 3 例外、k≥4 は族法則 τ=Λ(core)−4o−t (τ≥0→P(τ)、τ<0→AS、Λ は generic j=1,2,3→11,7,1 / j≥4→21−6j と (2,3) 例外表 7 エントリ、all-2s core j≥5 は AS)。E/D/F2/F3/W/S 形式は k≤3 のみに出現。証明は mex クロージャによる (s,y) 辞書式強帰納で、帰納ステップを 451,344 組成 (s≤36 全数・均衡/近接最大ファミリー掃引 M≤60・interior M≤51・fuzz) で機械検証し 0 失敗。K3772 の k≤4 予想と K3773 の k=5,6 UB 予想を上位互換で全称証明に昇格"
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
  - Row_4 master classification
  - fourth-row closed form
  - law4 family band
relations:
  - type: extends
    target: K3766
    note: Row_3 マスター分類に続き第4行の閉形式を確定。τ₄ := Λ(core)−4o−t は τ₂+τ₃ の延長上にあり、k≥4 では形式が AS/P(τ) に退化する (E/D/F は k≤3 専用)
  - type: extends
    target: K3772
    note: 0910z レーンの k≤4 法則予想 (sampling s≤30 + random) を全称証明へ昇格し、k=5,6 を含む全域を単一の族法則で被覆。SPEC 形状 S2a/S2b/S2c/S3a/S3b は本定理の F2/F3/D(2)/D(1)/E の強制パリティ制限と一致
  - type: proves
    target: K3767
    note: C クラス (t<0∧τ₂<0) all-σ 予想のうち k∈{5,6} スライスが族法則 (C⟹τ<0) から全称証明される。k≥7 スライスはセンサスのまま
  - type: proves
    target: K3773
    note: UB 領域 P 帯法則の k=5,6 例外表込みの記述が族法則+Λ 例外表として全称証明される (j=4 core (2,2,2,2)→P(0) 等、全例外で engine 一致確認済み)。k≥7 の不足階層は予想のまま
  - type: related
    target: K3770
    note: 行ごとの値域構造 (H ≤ 1+[R odd]) の Row_4 インスタンス。本定理は P(τ) 形状の τ を閉形式で与える
artifacts:
  - path: research/experiments/row4-master-1020z-20261229/NOTES.md
    role: notes
    note: 定理全文・証明構造 (base agreement + 辞書式帰納 + tail lemma)・カバレッジ議論・j≥7 観測
  - path: research/experiments/row4-master-1020z-20261229/law4.py
    role: law
    note: 法則の完全実装 (form_vals 含む、空組成対応)
  - path: research/experiments/row4-master-1020z-20261229/closure.py
    role: verifier
    note: シンボリック mex クロージャ検証器 (帰納ステップの機械検証、z=0 base セル除外)
  - path: research/experiments/row4-master-1020z-20261229/engine.py
    role: engine
  - path: research/experiments/row4-master-1020z-20261229/rowengine.py
    role: engine
  - path: research/experiments/row4-master-1020z-20261229/run_closure_full.py
    role: verifier
    note: RUN1 s≤36 全数 19,724 / RUN2 interior 924 / RUN3 stability 480、0 fail、シグネチャ安定 (RUN3 新規 0)
  - path: research/experiments/row4-master-1020z-20261229/run_closure_families.py
    role: verifier
    note: 均衡ファミリー掃引 (M^a×残り{1..5}、M 1..60): 27,510、0 fail
  - path: research/experiments/row4-master-1020z-20261229/run_closure_nearmax.py
    role: verifier
    note: 近接最大掃引 (値域 {M−4..M}∪{1..5}、M 6..60): 395,165、0 fail。ユニーク最大系の大 τ クラスをカバー
  - path: research/experiments/row4-master-1020z-20261229/verify_law4.py
    role: verifier
    note: law==engine 全組成 s≤24: 7,337、BAD 3 はすべて k=7 (スコープ外、j≥7 観測)
  - path: research/experiments/row4-master-1020z-20261229/final_checks.py
    role: verifier
    note: A: law==engine k≤6 s≤24 3,220 0 bad / B: fuzz 3,000 closure 0 fail + engine cross 33 0 bad / C: j≥8 プローブ
  - path: research/experiments/row4-master-1020z-20261229/base_check.py
    role: verifier
    note: base agreement 7/7
  - path: research/experiments/row4-master-1020z-20261229/run_closure_small.py
    role: verifier
  - path: research/experiments/row4-master-1020z-20261229/run_closure_cover.py
    role: verifier
    note: interior シグネチャ・センサス 141 種
  - path: research/experiments/row4-master-1020z-20261229/MANIFEST-sha256
    role: manifest
  - path: research/experiments/row4-master-1020z-20261229/output/verify_small.txt
    role: output
  - path: research/experiments/row4-master-1020z-20261229/output/verify_main.txt
    role: output
  - path: research/experiments/row4-master-1020z-20261229/output/verify_sweeps.txt
    role: output
experiment: research/experiments/row4-master-1020z-20261229/
---

# K3771: Row_4 (c=4) マスター分類定理 (全称証明、k≤6)

**スコープ**: pinned engine model 447f639d セマンティクス内。
Row_c(X,y) = H(y+B(X)−c, X, y)、B(X) = s+k−1、σ = s mod 2、
t = 2n−B、τ₂ = s−k−2n+4。**ピル数 k≤6 の全組成** (任意ピルサイズ)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定理 (全称、k≤6)

形式 (σ = s mod 2): AS = 定数 σ。P(τ) = y<τ で 1−σ、y=τ で 2、以降 σ。
D(τ) = y=τ のみ 2。E = [2, 1−σ, 2, σ, …] (y=0..2)。F2 = [1−σ,2,1−σ,2, σ, …]。
F3 = y=0,2 に 2。W(a,b) = y=a,b に 2。S1=(1,)、S3=(3,) の固定窓。

任意の組成 X (k≤6) に対し、Row_4(X,·) は次で完全決定される:

- **k=1**: (1,)→S1、(2,)→D(3)、(3,)→S3、(4,)→W(1,3)、n≥5→AS
- **k=2** (X=(a,b), a≥b, d=a−b; d の偶奇が σ を強制):
  d≥5→AS、d=4→F3、d=3→F2、d=2→P(4)、
  d=1→(b=1: F2 / b≥2: P(5))、d=0→(b=1: D(2) / b=2: P(4) / b≥3: P(6))
- **k=3**: o=1の個数、C=−1 (o=0) / +1 (o≥1)、τ=C−t:
  τ≥3→P(τ)、τ=2→E、τ=1→D(1)、τ≤0→AS。
  例外: (2,2,2)→D(1)、(2,2,1)→E、(2,1,1)→D(1)。all-ones (1,1,1)→AS
- **all-ones k≥3**: AS。空組成 (): AS (=全 0、engine base 整合)
- **k≥4**: core = 2以上のピル、j=len(core)、o=1の個数。
  all-2s core j≥5 → AS。それ以外 τ = Λ(core) − 4o − t、
  τ≥0→P(τ)、τ<0→AS (k≥4 に E/D/F 形式は出現しない)。
  Λ generic: j=1→11、j=2→7、j=3→1、j≥4→21−6j。
  Λ 例外表 (core 完全一致): (2,)→7、(3,)→9、(2,2)→3、(3,2)→5、
  (3,3)→5、(2,2,2)→−1、(2,2,2,2)→−5

## 証明構造

NOTES.md §2 に全文。骨子:

1. **行同一性と基底**: z=y+B−4=0 のセルは engine 定義で値 0。
  base 組成 7 個 (( )、(1,)、(2,)、(1,1)、(3,)、(2,1)、(4,)) で
  法則値 0 と一致 (base_check ALL OK)。
2. **選択肢**: 石子 (s−1, 同じ y)、1 の除去 (s−1, y+1)、toggle (同一組成,
  y−1)。(s, −y) 辞書式強帰納で整礎。
3. **クロージャステップ**: 子の形式を法則から計算し、mex(選択肢) が
  主張値に一致するかを全しきい値窓でシンボリック検証 (closure.py)。
  z=0 セルは mex 対象外 (定義値) で法則一致を別途確認。
  ステップが全 k≤6 組成で成立すれば帰納が完結する。
4. **tail lemma**: y が主張・全子のしきい値を超えると全選択肢は
  定数帯に入り、子は σ_c=1−σ、toggle は 1⊕σ を寄与し
  mex{1−σ, 1⊕σ}=σ が全形式の tail と一致。窓外は一様。
5. **カバレッジ**: クロージャ計算は (σ、主張形式+τ、子 (形式, 実効τ, 
  shift)) のみで決まり、τ = Λ−4o−t と子実効τ はパターンクラス内で
  t のアフィン関数 (相対オフセット固定)。Λ は j と (2,3) 例外表のみで
  ピルサイズに依存しない。よって (i) s≤36 全数は全例外クラス・境界
  相互作用パターンを網羅、(ii) 均衡ファミリー掃引 (M 1..60) は
  dup-max 系を全 τ (≤230) で、(iii) 近接最大掃引 (M 6..60) は
  ユニーク最大系を大 τ (≤117+) で機械検証済み。未掃引の更大 τ は
  一様 deep 区間の長さのみが異なり計算は同一。
  残るギャップ (正直な記録): クラス分類の完全性と deep 一様性は
  議論+機械安定化 (RUN3 新規シグネチャ 0、fuzz 0) によるもので
  形式化 (Lean 等) は未実施。

## 系

1. K3772 の k≤4 法則予想が全称証明に昇格 (sampling→closure 帰納)。
2. K3773 の UB 帯法則の k=5,6 記述 (例外表込み) が全称証明に昇格。
   例: (2,2,2,2,1)→P(0)、(n,n,1,1,1,1) τ₂=2→P(0)、(2^4,1^2)→AS、
   (n,n+τ₂−2,1,1,1)→P(τ₂) はすべて族法則+Λ 例外表の帰結で
   engine 一致を直接確認済み。
3. K3767 の C クラス all-σ の k∈{5,6} スライスが証明される
   (k≥7 はセンサスのまま)。
4. k≥4 の P 帯位置 τ₄ = Λ(core)−4o−t は τ₂ と
   τ₄ = Λ−4o+τ₂+2k−5 で接続 (K3773 の τ₂−4(k−4)+2m 表現と
   クラス毎に等価: Λ−4o = 21−6k+2m)。

## 検証 (全て単一決定的実行、output/ 参照)

- **クロージャ (帰納ステップ) 451,344 組成、0 失敗**:
  s≤26 全数 4,541 / s≤36 全数 19,724 (RUN1、シグネチャ 272 種) /
  均衡ファミリー 27,510 / 近接最大 395,165 / interior 924 (M∈{30,31}) /
  stability 480 (M∈{40,41,50,51}、新規シグネチャ 0) / fuzz 3,000
  (seed 20261229、ピル≤60)
- **law==engine**: k≤6 s≤24 3,220 組成 0 bad (窓 τ+3/min10)。
  全組成 s≤24 7,337 で BAD 3 件はすべて k=7 (スコープ外、j≥7 観測)
- **独立検証**: 0910z レーンの独立 engine 実装による全平面 s≤36 網羅
  (k≤4 全窓一致 2,380、k≥5 AS 領域 10,457、UB s≤30 20,960、
  全て 0 fail、K3772/K3773 および part 3b 検証拡張) と本定理は
  重複領域で完全一致
- base agreement 7/7

## 限界・未解決

- **j≥7 (k≥7) は法則外**: j=7 o=0 で Λ=−23 (no-2s) / −21 (with-2s)、
  j=8 で −29/−33、j=9 no-2s で Λ≤−44 と chain 予測 21−6j から大幅に
  外れ、境界は再帰的に深部へシフト (NOTES §6)。dup-max o=0 の τ=0 
  D 子が帯下 AS に落ちるのが破綻機構で、k≤6 では R 子/2ピル D₂ 子/
  U 子が rescue する。j≥7 の第二階層バンド参数は未発見 (次課題)
- k≥7 UB 不足階層 (K3773 の 43 ミスマッチ構造) は予想のまま
- 証明の形式化 (Lean 等) は未実施
- Row_5 (c=5) 以降は管轄外

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。
