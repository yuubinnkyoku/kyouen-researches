# DEF4-D6 法則 + V18/V19 電池 (0715z fast lane, 2026-12-28)

DEF4 系列 5 点目。H(s-4, X, s-10)、s>=10 の完全クラス法則。
K3619 出版直後に着手。出版前の最新 main で DEF4-D6 が未着手である
ことを確認予定 (push 直前に再確認)。

## 1. 法則 (claims_def4d6.js)

分類記法は K3593..K3619 と同一。値関数は DEF4 系の parp(s) = 2*(s%2)。

- **ones** → parp(s)。**D6 でデフォルト層が復帰** (D7 は 0 一様、
  D8/D9 は parp/1 デフォルト。ones の層構造は D で振動)。
- **m1** (Y=[m]): m=2 → 0 一様 (定義域 r>=8)。m>=3 は
  r=0→0・r=1→1・r=2→0・r>=3→parp(s)。
  **m=3 は D6 では特異点ではない** (parp 層に従う)。
- **p2** (all 2s) → parp(s) 一様 (r 例外層なし。D7 は j=2→1・r<=2→1
  だったので D6→D7 で r 例外層が新規出現)。
- **p3** (all 3s): r=1→1・r=2→0・他→parp(s)。
- **mu4/mu5** (同一法則): r=0→0・r=1→1・r=2→0・r>=3→parp(s)。
- **mu3** (n1/R 同一法則): r=1→1・r=2→0・他→parp(s)。
- **mu2** (min=2, mixed): r=1→parp(s)・r=2→0・r>=3→parp(s)・
  r=0 は j=1→1 一様・j>=2 は R=[3]→1・他→parp(s)。

mu2 r=0 の j=1→1 層と j>=2 の R=[3] 例外は census s=10..24 の
(j, R-shape) 全ダンプで確定 (j=1 は 367 行すべて 1、j>=2 は
R=[3] の 7 行のみ 1 で他 605 行は parp(s) に一致)。

## 2. 検証

- census s=10..24: 7,241 bad=0
- OOS s=25..30: 21,291 bad=0 (--max-old-space-size=6144)
- far-OOS s=31..34: 37,644 bad=0 (1500 族/chunk fresh node 27 chunk)
  → **envelope s<=34、合計 66,176 族 engine bad=0**
- TAMPER 24/24 検出 (in-process census s=10..28 再生成 18,363 行)。
  m1 m=2→0・mu2 r=0 j=1→1・R=[3] 例外も単独ミューテーションで検出
  (t=24 は R=[3] 例外を R=[4] に拡張するミューテーションも検出)。
- 独立 Python xcheck (生再帰・独立ポート): s=10..24 7,241
  badClaim=0 badEngineVsJS=0 (三重検証)。

## 3. V18 電池: DEF4-D8 縦還元 B子 closure (主成果)

def4d8 = mex{A子 def4d7claim (K3619)、B子 def4d6claim (NEW)、
C子 1^engine DEF5-D8} が s=12..30 (28,434) で engine H(s-4,X,s-12)
とも K3613 def4d8claim 正典とも 0 不一致。
→ K3619 V15 の B子 closure。**DEF4-D8 縦還元の残 engine 依存は
C子 (DEF5-D8) のみ (A子・B子とも claim-only)**。C子発火条件は
z=s-12>=1 (s>=13、s=12 は C子なし)。

## 4. V19 電池: DEF4-D7 縦還元 A子 closure

def4d7 = mex{A子 def4d6claim (NEW)、B子 engine DEF4-D5、
C子 1^engine DEF5-D7} が s=11..30 (28,490) で engine H(s-4,X,s-11)
とも K3619 def4d7claim 正典とも 0 不一致。
→ K3619 の A子 closure。DEF4-D7 縦還元の残 engine 依存は
B子 (DEF4-D5)・C子 (DEF5-D7) のみ。C子発火条件は z=s-11>=1 (s>=12)。

## 5. 構造観察 (定理ではない): m1 m=3 特異点は D7 固有

engine 直接計算 (本 kit 作業中、pinned engine 865b2f71):
- D7 で m=3→1: DEF2-D7 (r=6..21, s=9..24)・DEF3-D7 (K3615)・
  DEF4-D7 (K3619) — κ=2,3,4 すべて。
- D6 で m=3 は特異点でなくデフォルト parity に従う:
  DEF2-D6 m=3 → parp(s) (r=5..21)・DEF3-D6 m=3 → par(s) (r=6..21)・
  DEF4-D6 m=3 → parp(s) (census 全 r>=7) — κ=2,3,4 すべて。
→ m=3→1 特異点は D レベルの現象で κ に非依存、かつ D7 で局在。
(各点の法則 envelope 内での観察。DEF2-D7/D6・DEF3-D6 は単一
クラスの直接計算で、法則全体の検証ではない。)

## 6. STATUS / NEXT

STATUS: 全称定理ではなく機械検証済み予想 (DEF4-D6 法則 envelope
s<=34、V18/V19 電池 envelope s<=30)。

NEXT:
- DEF5-D8 法則化 → V18 C子 closure (DEF4-D8 が 3子すべて
  claim-only の 5 本目の完全 chain に)
- DEF5-D9 法則化 → V16 C子 closure (DEF4-D9 も完全 chain 化)
- DEF4-D5 (H(s-4,X,s-9), s>=9) 法則化 → V19 B子 closure
- DEF3-D6 は 0630z/0650z レーンが NEXT 宣言済み: 着手前に必ず
  最新 main を確認

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。
