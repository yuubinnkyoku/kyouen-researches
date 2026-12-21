# 2026-12-15 高速レーン(s0) 0245z セッション: K2367次課題(a)決着（K2368・定理BBOX-EMPTY+UNIT-BAND+f-STRUCT・BINDERCF_OK checks=884177 failures=0・3回byte-identical・~9.5s・float不使用）: bbox閉定義域では帯非空⟺隣接ペア、binderは常に垂直単位隣接点、盤面census全数値の閉形式導出、7260ペア完全O(1)証明書、midrow killerは線分中間点（中点ではない）

## 成果1（BBOX-EMPTY・手証明）

任意のペア{q1,q2} ⊂ Z² と bbox(q1,q2) ∩ Z² ⊆ D なる定義域 D:

- g ≥ 2: 線分中間点 q1 + k·(d/g)（k = 1..g−1）は B = 0・
  A = (d²/g²)k(k−g) < 0 で全 witness disk の killer。
  **K2367 MIDROW の記述「中間線分点」の実装上の killer は中点 m
  ではなく線分中間点**（m ∈ Z² は d/2 ∈ Z² が必要で、g 奇数の
  ペアでは m ∉ Z²。例: d = (−6,−3), g = 3）。本セッションの
  初回実装が中点を使って part B に破綻し、検証器が検出・修正
  （開発開示）。
- g = 1・d² ≥ 2: bbox 内に明示 blocker 対 p₊, p₋（B 符号相反・
  A ≤ 0）で T₊ ≤ f(p₊) ≤ 0 ≤ f(p₋) ≤ T₋、帯は空。
  混合パリティ（d² ≥ 5）は m から距離 ½ の2点、両奇数 d² = 2 は
  Thales 2点（A = 0, B = ±1）、両奇数 d² ≥ 10 は m ± (½,½) の
  4点（A < 0、B = ±(d_x±d_y)/2 ≠ 0 両符号）。全 blocker が
  軸平行 bbox 内なので bbox閉定義域（11×11 盤面を含む）すべてに
  適用可能。

**遠いペアの exact 2-tie は「定義域が bbox を切る」現象**:
metallic ペア（すべて g=1・d² ≥ 2）が半平面 H で 2-tie を持つ
のは H が bbox blocker の一部を排除するから。(5,2) 実例:
t1=(5,1), t2=(31,6): blocker (18,3) は H 外・(18,4) は H 内で
T₊ ≤ −175/26、原点が T₋ = −161/2、帯 (−161/2, −175/26) は
K2366 EXISTENCE-ALL の λ* = −τ/2 = −135/2 を含む（整合確認）。

## 成果2（UNIT-BAND・手証明）

g = 1・d² = 1: η = B ∈ Z、ξ 半整数、f = (ξ²+η²−¼)/(2η)。
f = ½ は (±½,1)（垂直単位隣接点 q1±v, q2±v）でのみ、他の同側
格子点は |f| ≥ 1。よって T₊ = ½ ⟺ 垂直隣接点 ∈ D（binder は
ちょうどそれ）、T₋ 対称。λ = 0（Thales 中点）は全 unit band に
含まれ任意の定義域の任意の隣接ペアの witness。

## 成果3（BOARD-CLOSED-FORM・K2367 B1/B2 全数値の閉形式導出）

- 非空帯 = ちょうど 220 隣接ペア（水平 110 + 垂直 110）。
  内部 180 は (−½,½)・binder 2+2、縁 40 は半直線。
- λ₀ ∈ band ⟺ B<0 側が盤上で空: 下縁水平 10（det = 0）+
  右縁垂直 10（det = 10）= 出版値 pos 10 / zero 10 / neg 0 の導出。
- 原点 binder ⟺ 原点が垂直隣接点（{(0,1),(1,1)} → T₋、
  {(1,0),(1,1)} → T₊）または反対角 Thales blocker
  （{(0,1),(1,0)}、f = 0）= 出版 bind_low 2 / bind_high 1 の導出。
- λ₀-MARGIN 則は 1364/7260: unit ペアでは λ₀∈band は縁現象で
  margin と無関係（K2366 則の metallic 特有性の構造的説明）。
- t_low_none/t_high_none 110 = 下縁全水平 55 + 右縁全垂直 55
  （隣接に限らない）の導出。

## 成果4（f-STRUCT・一般 binder 構造・手証明）

AM-GM 平方恒等式 f² − (ξ²−¼) = (η²−ξ²+¼)²/(4η²)、f の ξ²
単調性、η 単調性（|ξ| < ½ で狭義増加）、m 反射の対称性。
binder 二分法: T₊-binder は「線分上側点で最小 η」または
「線分外点で f ≥ √(ξ²−¼) ≥ 0」。盤面 census では全 binder が
境界ケース (|ξ|,|η|) = (½,1)——K2367 (a) の答え: 盤面 binder に
辺・角・対角線構造はなく常に垂直隣接点。

## 成果5（computed・独立再現 + 完全証明書）

- part A: disk identity 646800 実例、f-STRUCT 恒等式全grid検証。
- part B: |d|∞ ≤ 20 全 1680 差ベクトル × 3 オフセット: bbox 帯空
  3060 原始例（near2 2064 + near4 996）+ 1968 合成例（中間点
  killer）、d²=1 の bbox 帯は全直線（12 例）。
- part C: K2367 B1/B2 全数値の独立再現（上記）+ 7260 ペア完全
  O(1) 証明書（midrow 2768 / blocker 4272 = near2 2776 + near4
  1496 / unit 220）+ binder 分類（内部 180 binder 2+2・縁 40・
  シグネチャ (½,1) 全件）+ λ₀ 20 ペア・origin-edge 3 ペアの
  閉形式予測が brute と完全一致 + λ=0 ∈ 全 unit band。
- part D: 18 代表隣接ペア × 5800 部分矩形定義域で UNIT-BAND
  （矩形は隣接点を飛ばせないため T₊ ∈ {½, None} を実測）。

## 検証・出版

binder_closedform.py（stdlibのみ・float完全禁止・Fraction）。
BINDERCF_OK checks=884177 failures=0・3回 byte-identical（log と
JSON の sha256 一致・stderr 空）・~9.5s/run。開発中バグ1件を開示・
出版前修正（midrow killer 中点誤実装、part B の g 奇数ケースで
検出）。出版: kit 10ファイル + K2368 item + session log + K2367
マーカー【→ K2368 で決着】。

## エピステミック状態

BBOX-EMPTY・UNIT-BAND・f-STRUCT は手証明（恒等式・符号事実は
機械検証）。盤面 census は computed・完全列挙。**11×11 空盤は
UNKNOWN（不変）**・verdicts 不消費・check.py/build.py 未実行
（repo checkout なし・fast-lane 慣例・開示）・パソコン到達不可
（scheduled task 実行）。

## 次回レジューム

①K2368 次課題 (a): metallic 帯 T₊ の blocker 視点（K2366 (a) の
mirror 上端閉形式化と接続）。②K2368 (b): in-game 定義域での
blocker 枝刈りの実効測定（K2367 (b) 残り・df-pn interface）。
③K2368 (c): 原点 E-論法の成立条件の一般化（K2366 (c)/K2367 (c)）。
④K2366 次課題 (a)（mirror 帯上端 T₊ の閉形式化）は未着手のまま。
⑤K2363 次課題 (b)(c)(d) も未着手のまま。⑥並走活発（放物線
レーン・n11 pin-horizon・push直前HEAD再取得・KNOWLEDGE.md
read-modify-write注意）。⑦11×11 空盤は UNKNOWN 維持。
