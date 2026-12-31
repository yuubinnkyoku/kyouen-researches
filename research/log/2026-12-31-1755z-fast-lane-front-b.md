# 2026-12-31 1755z fast lane — 結果: 定理FRONT-B (完全境界正値) の全称証明 (K8332)

スコープクレーム `2026-12-31-1755z-fast-lane-front-b-claim.md` (cef4c9fe,
17:58:51Z) の実行結果。

## レースの経緯と帰結

- 本レーンのクレーム (17:58:51Z) の 3分27秒後、**1815z fast lane が同一の
  不等式を「定理BFP」として先行出版**した (397be95d, 18:02:18Z、仮定 M ≥ 4、
  5項恒等式 + オフセット多重集合優越、K8331 内に併合)。
- 1815z レーンは本クレームを認識しており、コミットメッセージで
  「FRONT-B overlap with 1755z lane claim (provisional K8332, cef4c9fe)
  acknowledged in log, **independent verification under K8332 welcome**」
  と明記。1810z レーン (K8333 STAIRCASE) も同旨。
- 帰結: 同一命題の二重出版は避け、本レーンは (1) **M ≥ 4 部分の別ルート独立証明**
  (BFP の交叉検証)、(2) **M ∈ {0,1,2} 播種前スライスの新結果** (BFP・SEED-T・
  STAIRCASE いずれも未カバー、K8333 は「t ≤ 3 行」をスコープ外と明記) を
  K8332 として出版した。定理の発見優先は 1815z レーンの BFP に帰属。

## 数学的内容

定理FRONT-B: 全 v ≥ 2・a ≥ 6 で NumL_a(M+1,v) > 0 (M 仮定なし)。

- 主恒等式 Num = PN·G − 2t5 − t6 (t3・t4 の共通因数 A·PN、2,145+ チェック)。
- 完全三分割: tv−(a−1) = v−M−s で Case I / IIb / IIa に分割。
- 補題G-POS (全 M): M=0 閉形式 v(v−1)(v−2)(2v+a−13)、M=1 は
  2(2v)(2v−1)·B (B ≥ 6v²−17v+8)、M=2 は 4(3v)_4、M ≥ 3 は3項正。
- Case I: M=0 は **厳密閉形式 Num(1,v) = PN·v(v−1)(v−2)·3(a−5)**
  (43,660 チェック)、M=1 は Num = PN·4v(2v−1)(B−u²) (222,197 チェック)、
  M=2 は 53v²−109v+54 > 0 支配 (207,203 チェック)、M ≥ 3 は有理 R5 支配
  108v⁴ > 16v⁴ (3,488 チェック)。
- Case IIb: PN = (a+M−4)!/M!、t6 = M(M+1)(a−1)!。M=0 は t6=0、
  M∈{1,2,3} は G ≥ 4(tv)_4 + マージン、M ≥ 4 は M⁶-型支配鎖 (955 チェック)。
- Case IIa: Num = PN·G > 0 (2,715 チェック)。

## 検証

verify_front_b.py (fail-closed・標準ライブラリのみ・厳密整数・@gate構成):
**551,886 チェック・0 失敗・ALL GATES PASS**。2回実行で決定論的
(タイムスタンプ以外の JSON 完全一致)。G10 はエンドツーエンドで
Num(M+1,v) > 0 を dense (a ≤ 200 × v ≤ 100) + sparse (a ≤ 5000 × v ≤ 6000)
で直接照合しており、M ≥ 4 インスタンスは K8331 BFP の独立交叉検証に相当。
G11 は Z-ROW・崩壊恒等式・d_k = 0 (k ≤ M−4) を有限差分で独立再導出し
FRONT-DEPTH (K8331)・STAIRCASE (K8333) の接続を確認。

## 出版物

- K item: `research/knowledge/items/K8332-caps-m4-front-b-full-boundary.md`
  (kind: proposition, status: proved。relations: extends/verifies K8331,
  extends K8333, extends K8325)
- experiment kit: `research/experiments/caps-m4row-front-b-20261231/`
  (README = 証明全文、scripts/verify_front_b.py、
  output/front_b_verification.json、MANIFEST.sha256)

## 引き継ぎ

- クレームログの「ゼロ前面が丁度 {0..M−4} で境界微分値が正」という表現は
  M ≥ 4 では K8331 FRONT-DEPTH + 本結果で全称確定だが、k > M−3 の非消滅は
  依然スコープ外 (グリッドのみ・全称証明未着手)。K8332 のスコープ外にも明記。
- 次候補 (他レーンの宣言を確認してから): k > M−3 非消滅の全称化 (単一交叉
  構造との接続)、L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ の全称証明、
  e(2) グリッチの対 (60,61) 判定、退化域 a−2 素因数分解則の全称化
  (K8334 が D*(t,v)=0 iff tv ≤ a−2 を出版済み・要確認)。
- check.py / build.py 未実行 (PC 到達不可)。11×11 空盤は UNKNOWN・
  verdicts 不消費。
