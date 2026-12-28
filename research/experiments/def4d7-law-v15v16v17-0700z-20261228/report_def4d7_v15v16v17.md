# DEF4-D7 法則 + V15/V16/V17 電池 (0700z fast lane, 2026-12-28)

DEF4 系列 4 点目。H(s-4, X, s-11)、s>=11 の完全クラス法則。
出版直前の最新 main で DEF4-D7 が未着手であることを確認
(0630z レーンの NEXT は DEF2-D4 → DEF3-D6 を宣言、DEF4-D7 は
両レーンの NEXT に不在)。

注意: 本 kit は 06:53Z ごろの実行環境リセット後、依存ファイル
(engine.js, claims_def4d8/def4d9/def3d7) を出版済み kit から
byte-exact 再取得して全検証を再実行したものである (結果は
リセット前と完全一致: census 7,199 bad=0, OOS 21,291 bad=0,
far-OOS 37,644 bad=0, TAMPER 29/29, Py xcheck bad=0,
V15/V16/V17 bad=0)。

## 1. 法則 (claims_def4d7.js)

分類記法は K3593..K3616 と同一 (X 降順、r=#1s、Y=X∖1s、mu=min(Y)、
R=Y∖2s、j=#2s、mn=min(R))。値関数は DEF4 系の parp(s) = 2*(s%2)。

- **ones** → 0 一様 (デフォルト層ではない。DEF3-D7 と同一)。
- **m1** (Y=[m]): m=3 → 1 (特異点。DEF3-D7 の m=3→1 と交差κで一致)、
  m=2/m>=4 は r=0→1・r=1→0・r=2→1・r>=3→parp(s)
  (m=2..8 は定義域で r>=3 が強制され parp 層のみ可視)。
- **p2** (all 2s): j=2 → 1 (定義域 r>=7)、j>=3 は r<=2→1・r>=3→parp(s)
  (DEF3-D7 の p2 と同一骨格、値関数のみ par 反転)。
- **p3** (all 3s): r=0→0・r=2→1・他→parp(s) (DEF3-D7 と同一)。
- **mu4/mu5** (同一法則): r=0→1・r=1→0・r=2→1・r>=3→parp(s)。
- **mu3** (n1・R 同一法則、D7 では R=[4] 例外なし): r=2→1・他→parp(s)。
- **mu2** (min=2, mixed): r=1,r=2→1・r>=3→parp(s)・r=0 は j で分岐:
  - j=1: mn=3 ∧ s 奇 → 2、他 → 0
  - j>=2: R=[4] または R=[3,3] → 0、他 → 1 (tight 集合の値が 2 でなく 0)

mu2 r=0 j=1 の「mn=3 ∧ s 奇」層は census s=11..24 の (j, R-shape)
全ダンプで確定 (2 は 86 行すべて mn=3・s 奇、[9,8] s19 など
mn>=4 の s 奇は全て 0)。j>=2 の tight 集合 {[4],[3,3]} も全行
ダンプで確定。

## 2. 検証

- census s=11..24: 7,199 bad=0
- OOS s=25..30: 21,291 bad=0 (--max-old-space-size=6144)
- far-OOS s=31..34: 37,644 bad=0 (p(31)=6,842 / p(32)=8,349 /
  p(33)=10,143 / p(34)=12,310、1500 族/chunk fresh node 27 chunk)
  → **envelope s<=34、合計 66,134 族 engine bad=0**
- TAMPER 29/29 検出 (in-process census s=11..28 再生成 18,321 行)。
  m1 m=3 特異点・mu2 r=0 j=1 の mn=3/s奇ゲート・j>=2 tight 集合も
  単独ミューテーションで検出 (t=29 は tight を R=[5] に拡張する
  ミューテーションも検出)。
- 独立 Python xcheck (生再帰・独立ポート): s=11..24 7,199
  badClaim=0 badEngineVsJS=0 (三重検証)。

## 3. V15 電池: DEF4-D8 縦還元 A子 closure

def4d8 = mex{A子 def4d7claim (NEW)、B子 engine DEF4-D6、
C子 1^engine DEF5-D8} が s=12..30 (28,434) で engine H(s-4,X,s-12)
とも K3613 def4d8claim 正典とも 0 不一致。
→ K3613 V11 電池の A子 closure。DEF4-D8 縦還元の残 engine 依存は
B子 (DEF4-D6)・C子 (DEF5-D8) のみ。C子発火条件は z=s-12>=1
(s>=13、s=12 は C子なし)。

## 4. V16 電池: DEF4-D9 縦還元 B子 closure (A子も K3613 claim)

def4d9 = mex{A子 def4d8claim (K3613)、B子 def4d7claim (NEW)、
C子 1^engine DEF5-D9} が s=13..30 (28,357) で engine H(s-4,X,s-13)
とも K3614 def4d9claim 正典とも 0 不一致。
→ DEF4-D9 縦還元の残 engine 依存は C子 (DEF5-D9) のみ
(A子・B子とも claim-only)。C子発火条件は z=s-13>=1 (s>=14)。

## 5. V17 電池: DEF3-D7 縦還元 C子 closure

def3d7 = mex{A子 engine DEF3-D6、B子 engine DEF3-D5、
C子 1^def4d7claim (NEW)} が s=10..30 (28,532、s=10 は z=0 で
C子なし) で engine H(s-3,X,s-10) とも K3615 def3d7claim 正典
(kit 収録の byte-exact 正典ファイル) とも 0 不一致。
→ K3615 V11-FULL 電池の C子 closure。DEF3-D7 縦還元の残 engine
依存は A子 (DEF3-D6)・B子 (DEF3-D5) のみ。C子発火条件は
z=s-10>=1 (s>=11)。

## 6. 構造観察 (定理ではない)

- DEF4-D7 の mu2 r=0 j>=2 tight 集合は {[4],[3,3]} で、値が 0
  (DEF4-D8 では {[5],[4,3],[3,3,3]} で値 2、DEF3-D7 では
  {[4],[3,3]} で値 2)。D8→D7 で tight 集合が「1 つ小さい部品構成」
  に移り、値も 2→0 に反転。D9→D8→D7 で r 例外層が下に寄る
  (D9: r∈{1,3}、D8: r∈{0,1,2,3}+parp、D7: r∈{0,1,2}+parp)
  単調複雑化傾向は DEF2/DEF3 系と同傾向。
- m1 m=3→1 は DEF3-D7 (K3615) と DEF4-D7 で共通 (κ に依存しない
  D7 レベルの現象か。要: DEF2-D7 での照合)。
- ones→0 は DEF3-D7 と同一 (DEF4 の D8/D9 は ones がデフォルト層
  だったので、D7 で「ones がデフォルト層でなくなる」境界)。

## 7. STATUS / NEXT

STATUS: 全称定理ではなく機械検証済み予想 (DEF4-D7 法則 envelope
s<=34、V15/V16/V17 電池 envelope s<=30)。

NEXT:
- DEF4-D6 (H(s-4,X,s-10), s>=10) 法則化 → V15 B子 closure
  (DEF4-D8 の残依存が A/B claim-only の 2/3 に)
- DEF5-D8 / DEF5-D9 法則化 → V15/V16 C子 closure
  (DEF4-D9 が 3子すべて claim-only の 5 本目の完全 chain に)
- DEF3-D6 法則化は 0630z レーンが NEXT 宣言済み: 着手前に必ず
  最新 main を確認
- DEF2-D7 の m1 m=3 挙動の照合 (m=3 特異点の κ 依存性)

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。
