# DEF3-D6 法則 + V12''/V10' 電池 (0710z fast lane, 2026-12-28)

## 1. DEF3-D6 法則 (H(s-3, X, s-9), s>=9, kappa=3)

census s=9..24 (7,271 族) から抽出。値関数は DEF3 系列の par(s) = 2*(1-(s%2))。

- **ones** → par(s)
- **m1**: m=2→0 (特異点・X=[2,1^r], r>=7)、r=0→0、r=1→1、r=2→0、r>=3→par(s)
- **p2**: r=2→0、他 par(s)
- **p3 / mu3 (n1・R 統合)**: r=1→1、r=2→0、他 par(s) (p3 と mu3 が同一法則)
- **mu5 / mu4**: r=0→0、r=1→1、r=2→0、r>=3→par(s)
- **mu2**: r=0 は j=1→1・R=[3] (X=[3,2^j], 定義域で j>=3)→1・他 par(s)、
  r=1→par(s)、r=2→0、r>=3→par(s)

抽出経緯: 初版は m1 の m=2 特異点を見落とし census 8 bad (X=[2,1^(s-2)]
の偶 s 行のみ・集計の m1|r=8,10,12.. vsPar{0x1} として出現)。m=2→0
追加で一発 bad=0。

## 2. 検証

- census s=9..24: 7,271 族 bad=0
- OOS s=25..30: 21,291 族 bad=0
- far-OOS s=31..34: 37,644 族 (27 chunk, 1500 族/chunk, chunk 毎
  fresh node) bad=0
- 計 66,206 族 engine bad=0、envelope s<=34
- TAMPER 32/32 検出 (s=9..30 の 28,562 行への 32 変異)
- 独立 Python xcheck (生再帰・独立ポート): s=9..24, 7,271 族 bad=0

## 3. V12'' 電池: DEF3-D8 縦還元の完全 claim-only 化 (5本目)

def3d8 = mex{A子 def3d7claim (K3615 等価), B子 def3d6claim (NEW),
C子 1^def4d8claim (K3613)} が s=11..30 (28,490 族) で engine
H(s-3,X,s-11)・K3608 def3d8claim 正典の両方と 0 不一致。

→ **DEF3-D8 縦還元の 3 子すべてが claim-only (5本目の完全 chain)**。
完全 chain: DEF2-D9 (K3609)・DEF2-D8 (K3611)・DEF2-D7 (K3615 V11-FULL)・
DEF3-D9 (K3616 V14)・DEF3-D8 (本 kit)。

## 4. V10' 電池: DEF2-D6 縦還元の C子 closure

def2d6 = mex{A子 def2d5claim (K3612), B子 engine DEF2-D4,
C子 1^def3d6claim (NEW)} が s=8..30 (28,584 族) で engine
H(s-2,X,s-8)・K3611 def2d6claim 正典の両方と 0 不一致。

→ DEF2-D6 縦還元の残 engine 依存は B子 (DEF2-D4) のみ。

## 5. 構造観察 (定理ではない)

- m1 の特異点は D レベルで移動: D6 は m=2→0、D7 は m=3→1 (K3615)、
  D8 は m=2→1 (K3608)。
- p3 と mu3 (n1/R) が D6 で同一法則に統合 (D7 では mu3 は r=2→1 の
  純粋 par 層・D8 では mu3R に R=[4] 例外)。
- mu2 r=0 の例外集合は D6 では {j=1} ∪ {R=[3]} → 1 (D7 は
  mn=3→par/tight {[3,3],[4]}→2、D8 は mn>=4→1・j>=2→0)。
- 値関数 DEF3=par は D6 でも不変 (deficit 偶奇交替 DEF3=par の
  D6 レベルでの確認)。

## 6. 慣例の開示

- engine.js は kit ピンと byte-exact (git-blob 563e361faf,
  sha256 865b2f7168e31179)。依存正典 claims は repo git-blob と
  照合済み (def3d8 cabc1900b2, def4d8 e08109d08b, def2d6
  6a5b8e8308)。claims_def3d7.js・claims_def2d5.js は本レーンの
  独立抽出 (K3616・K3617 で K3615・K3612 正典と機能等価検証済み)。
- 11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS adjudication は chain owner 専権・
  check.py/build.py 未実行 (scheduled task, PC 到達不可)。
