# DEF3-D7 法則 (v13) — deficit-3 D7 点 H(s-3, X, s-10), s>=10, kappa=1

Fast lane 2026-12-28 0630z。K3612 NEXT「DEF3-D7 法則化 → DEF2-D7 の
C子 closure」をクローズ。出版直前の最新 main で DEF3-D7 が未着手
であることを確認 (def3d7 kit なし・K3615 空き)。

## 1. 法則 (claims_def3d7.js)

分類記法は K3593..K3612 と同一 (X 降順、r=#1s、Y=X∖1s、mu=min(Y)、
R=Y∖2s、j=#2s、mn=min(R))。値関数は DEF3 系の偶奇反転 par(s) =
2 if s 偶 else 0。

- **ones** → 0 一様 (DEF2-D5/D6/D8 と違いデフォルト層ではない)。
- **m1** (Y=[m]): m=2 → par(s) (定義域 r>=8)、m=3 → 1 (定義域 r>=7)、
  m>=4 は r=0→1・r=1→0・r=2→1・r>=3→par(s)。
- **p2** (all 2s): j=2 → 1 (定義域 r>=6)、j>=3 は r<=2→1・r>=3→par(s)
  (r=3 は s 奇のみ出現で 0=par と区別不能、par(s) として実装)。
- **p3** (all 3s): r=0→0・r=2→1・他 (r=1, r>=3)→par(s)。
- **mu4 / mu5** (同一法則): r=0→1・r=1→0・r=2→1・r>=3→par(s)。
- **mu3** (n1・R 同一法則): r=2→1・他→par(s)。
- **mu2** (min=2, mixed): r=1,r=2→1・r>=3→par(s)・r=0 は j で分岐:
  - j=1: mn=3 ∧ s 偶 → 2、他 → 0
  - j>=2: R=[3,3] または R=[4] → 2、他 → 1

mu2 r=0 の j>=2 例外層は census s=10..24 の (j, R-shape) 全ダンプで
確定 (例外は R=[3,3]・R=[4] のみ、他は全形状で 1)。j=1 の
「mn=3 ∧ s 偶」も全行ダンプで確認 (mn>=4 は s 偶でも 0)。

## 2. 検証

- census s=10..24: 7,241 bad=0
- OOS s=25..30: 21,291 bad=0 (--max-old-space-size=6144 必須)
- far-OOS s=31..34: 37,644 bad=0 (p(31)=6,842 / p(32)=8,349 /
  p(33)=10,143 / p(34)=12,310、1400 族/chunk fresh node 28 chunk)
  → **envelope s<=34、合計 66,176 族 engine bad=0**
- TAMPER 41/41 検出 (in-process census s=10..30 再生成 28,532 行、
  --max-old-space-size=6144 必要)。mu2 r=0 の
  j=1/j>=2 分岐・R=[3,3]/R=[4] 例外も単独ミューテーションで検出。
- 独立 Python xcheck (生再帰・独立ポート): s=10..24 7,241 bad=0

## 3. V11-FULL 電池: DEF2-D7 が 3 本目の完全 claim-only chain

def2d7 = mex{A子 def2d6claim (K3611 正典 cc24e2a5)、
B子 def2d5claim (K3612 正典 359d4d11)、C子 1^def3d7claim (NEW)}
が s=9..30 (2,647+6,582+9,164+10,169 = 28,562 族、4 chunk、
s=9 edge は z=0 で C子なし) で engine H(s-2,X,s-9) とも
K3609 def2d7claim 正典 (547ed442) とも 0 不一致。

→ K3609+K3611+K3612+本 NEW の 4 独立法則が単一 mex で整合。
DEF2-D7 は DEF2-D8 (V9-FULL) に次ぐ 3 本目の完全 claim-only chain。
子構造は K3605 corrigendum パターン (A子=同 deficit D-1 family s-1
z 不変・B子=同 deficit D-2 family s-1 z+1・C子=deficit+1 同 D
family s z-1 1^付き) を再確認。

## 4. 構造観察 (定理ではない)

- DEF3 系 (def3d8 K3608・def3d9 v7・def3d10 v5・def3d7 本) は
  par(s)=偶で 2 (DEF2 系 parp と偶奇反転)。
- d を下げる (D8→D7) と mu2 r=0 に j 分岐・R-shape 例外が出現し
  複雑化 (D5→D6→D7 の DEF2 系単調性と同傾向)。
- m1 の m=3→1 は DEF3-D7 固有の特異点 (m=2 は par、m>=4 は
  r レイヤー)。DEF3-D8 では m=3 は parp 型だったかは要照合。

## 5. STATUS / NEXT

STATUS: 全称定理ではなく機械検証済み予想 (envelope s<=34、
V11-FULL 電池 envelope s<=30)。

NEXT:
- DEF2-D4 (H(s-2,X,s-6), s>=6) 法則化 → V10 B子 closure
- DEF3-D6 (H(s-3,X,s-9), s>=9) 法則化 → V10 C子 closure →
  DEF2-D6 が 4 本目の完全 claim-only chain
- DEF3-D7 の far-OOS s=35..37
- K3613/K3614 (DEF4-D8/D9, 0620z lane) との縦方向整合
  (def4d8/def4d9 の子に def3d7 が現れるか要照合)

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。
