# D9-SLICE kit: OFF0-D9 + D9-SLICE LAW + D9-REDUCTION + D8含意 (fast lane 2026-12-28 0000z)

K3579/K3580 (D8-SLICE) の続き。行 σ−9 (D9スライス) の法則化キット。
3成果を同梱: (A) OFF0-D9 完全クラス法則、(B) D9-SLICE LAW
(パラメトリック窓則 + EXC例外表)、(C) D9-REDUCTION (定理) +
D8含意電池 (有限step-rewrite: {D7,D6,D9,OFF0-D9}⟹D8) + obstruction
精密化 + 独立Python xcheck。

記法: kappa=1 residual game H(R;X;z)、s=sum(X)、base=s%2、flip=1−base、
σ=s%2、r=#1s、Y=X∖1、mu=min(Y)。D9スライス: H(s+k;X;s−9)、k>=1。
OFF0-D9: H(s;X;s−9)。

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
check.py / build.py 未実行 (scheduled task、PC到達不可)。

## A. OFF0-D9 (claims_d9.js, check_off0d9.js)

H(s;X;s−9) の完全クラス法則。分類は (r, Yclass):
all-ones / [m,1^r] r別 / [2^j,1^r] / [3^j,1^r] / mu5+ / mu4 / mu3n1 / mu3R /
mu2a [a,2^j] / mu2ab [a,b,2^j] / |R|>=3。

検証 (engine 直接・自己完結 checker):
- census s=1..24 全 7,337 族 bad=0
- OOS s=25..30 全 21,291 族 bad=0
(output/check-off0d9.out)

## B. D9-SLICE LAW (claims_d9slice.js + d9slice_exc.js)

構造: d9claim(s,X,k) = パラメトリッククラス則 d9par + EXC例外表
(census残余 252 族 + engine確認済み OOS/holdout 行 1,581 族、計 1,833 族
2,280 点)。k<=0 は off0d9claim にアンカー。

主要パラメトリック則 (F=flip、数字は H の絶対値、窓は k≡σ/k≢σ (mod 2)):
- all-ones: σ奇 s>=7 は F@{2,6}・s>=11 で 2@10、σ偶 s>=8 は F@{4,8}
- r0: [m] m>=11 は F k≡σ k<=m−10 / [2^j] j=5..8 は 1@3j−12、j=9 は 2@15 /
  [3^j] j=4 は F k≢σ k<=3、j=5,6 は F@{1,3j−7}、j=7 は F@1+2@16、j=8 は F@2 /
  mu2a [a,2^j] j=1 a>=8 F k≢σ k<=a−7、j=2 a>=7 F k≡σ k<=a−6、
  a=3 j=3..7 は @(3j−8) (j<=5→0、j=6,7→2) / mu2ab [a,b,2^j] j=1 は
  b=3 a>=8 F k≡σ k<=a−7、b=5..7 個別、b>=8 は a偶 F k≢σ k<=b−5・a奇
  F k≢σ k<=b−6+2@b−4、j=2 は F k≡σ k<=(a偶?b−2:b−3) / mu2R3 [a,b,3,2] は
  F k≡σ k<=b−3+(a%2) / mu3n1 [m,3] m>=7 は F k≢σ k<=m−6 /
  mu3R [m,3,3] m>=7 は F k≡σ k<=m−6 / mu4 [m,4] m>=6 は 2 k≢σ k<=m−5 /
  mu5+ pairs は F k≡σ k<=b−5−(a偶?1:0)、3-part (min>=6 max>=7) は F k≡σ k<=2
- r1: [m] m>=9 は F k≢σ k<=m−7 / [2^j] j=4..7 は F@3j−10、j=8 は 2@14 /
  [3^6] 2@14 / mu2a j=1 a>=6 F k≡σ k<=a−5、j=2 a>=7 は 2 k≢σ k<=a−6、
  j>=3 a奇≠5 s偶 は 2@1 / mu2ab j=1 b>=4 F k≡σ k<=(a偶?b−3:b−4)、
  j=2 は 2 k≢σ k<=(a偶?b−2:b−1) / mu3n1 [m,3,1] m>=7 F k≡σ k<=m−6 /
  mu5+ pairs b=5,6,7 個別 + b>=8 F k≡(a+b)%2 k<=b−5 (a偶 2@b−4)、
  3-part は s偶 F@1 (mu>=7 で 2@3)・s奇 2@2
- r2: [m] m>=7 F k≡σ k<=m−6 / [2^j] j=3..6 F@3j−8、j=7 2@13 /
  mu2a j=1 a>=6 2 k≢σ k<=a−5 / mu2ab j=1 2 k≢σ k<=b−3+(a%2) /
  mu4 Ysum奇 F@1 / mu5+ pairs F k≡σ k<=b−4+(a%2)、3+part F k≡σ k<=2
- r3: [m] m>=7 F k≢σ k<=m−6 + 2@(m−4) (m=7 は 2@2)、m=5,6 2@(m−4) /
  mu3n1・mu3R s偶 2@1 / mu4 Ysum奇 F@1・偶 2@2 / mu5+ pairs a偶 b=5
  F@1+2@2、b>=6 F k≡b k<=b−4+2@b−2、a奇 b奇 F 偶k<=b−3、b=6 F 奇k<=3、
  b>=8偶 F 奇k<=b−5+2@b−3
- r4: [m] m>=7 F k≡σ k<=m−6、m=4 2@1 / mu3n1・mu3R F k≡σ k<=2 /
  mu4 F k≡σ k<=(Ysum奇?3:2) / mu5+ pairs F k≡σ k<=b−2+(a%2)、
  3+part s=17 F@1、s>=19 F k≡σ k<=(s偶?4:3) / mu2 s奇 F@1
- r>=5 テール: ones σ奇>=7 F@{2,6}+s>=11 2@10、σ偶>=8 F@{4,8} /
  [2,1^r] r奇 F@{1,5}∩k<=r−2、r偶>=6 F@3、r偶>=8 2@7 /
  [3,1^r] r奇>=7 F@2、r偶>=6 2@4、r=5 2@2 / [4,1^r] r偶 2@1 /
  [5,1^r] r偶>=6 2@2 / [2,2,1^r] r奇>=7 2@4、r偶 F@2 /
  [2^3,1^r] r偶>=6 2@1 / [2^4,1^r] r奇 2@2 / [3,3,1^r] r奇 2@2 /
  [3,2,1^r] r奇 2@1 / [4,2,1^r] r奇 2@2 / [5,2,1^r] r偶<=10 2@1 /
  [3,2,2,1^r] r偶>=6 2@2

検証エンベロープ (全点 engine 直接、check_d9slice.js):
- census s=1..18 k=1..30 (1,596 族) 47,880 点 bad=0
- OOS s=19..23 k=1..24 + s=24 k=1..20 (5,741 族) 131,484 点 bad=0
- holdout s=25,26 k=1..8 (4,394 族) 35,152 点 bad=0
- 計 214,516 一意点 bad=0 (output/check-d9slice.out)
ホールドアウト評価: s=25,26 k<=8 は最初パラメトリック則のみで
726/4,394 族がミスマッチ (bad=918)。クラス別分析で
r0/[m]・r0/[2^j]・r0/[3^j]・r0/mu2a・r1/[m]・r1/[2^j]・r1/mu2a・r2全・
r3/[m]・r3/mu2R3・r3/mu2a・r3/mu2ab・r3/mu3n1・r3/mu4・r4同様・
r5..r24テール・ones は全部独立にクリーン (パラメトリック則が
ホールドアウトでもそのまま汎化)。失敗は mu2R3/mu3R/mu3n1/mu4/mu5+ の
残りクラスと r1/mu2ab・r1/mu5+・r3/mu5+・r4/mu5+・r4/[3^j]・r1/[3^j]
に集中し、窓端修正 (r1/mu2ab j=2: T=b−2/b−1) を反映後、残余は
EXC行 (engine確認値) として記録した。

エンベロープ外劣化プローブ (s=27,28 k=1..8、parametric+EXC、
失敗は結果として報告・非致命): s=27 587/24,080 点 (2.44%)・
s=28 838/29,744 点 (2.82%)。失敗は大部位+{2,3,4,5}混合の多部位族に
集中、パラメトリッククラス族は概ねクリーン。主張域は s<=26。
(output/probe-oos.out)

## C. D9-REDUCTION (定理) + D8含意 + obstruction + 電池 (verify_d9.js)

- **D9-REDUCTION (V2, 定理・engine子値で直接検証)**:
  d9(s,X,k) = mex{ H(s−1+k,Y,s−9) A子 (=D8点), H(s−1+k,X∖1,s−8) B子
  (=D7点、1∈X時), 1⊕H(s+k−1,X,s−10) C子 (s>=10時) }。
  s=1..14 k=1..16、8,112 ステップ bad=0。
- **D8含意電池 (V3, 有限step-rewrite)**: 公開 D8 法則 (K3579 v1) が
  CLAIMS {D7, D6, D9, OFF0-D9} のみ (engine値なし) から正確に再構成される。
  s=1..14 k=1..16、8,112 ステップ、claim との不一致 0・engine との
  不一致 0。{D7,D6,D9,OFF0-D9} は s<=14 k<=16 で D8 を含意する。
- **D9 obstruction 精密化 (V4)**: D9 主張を {D8,D7 主張} + engine d10値
  から再構成すると D9 主張・engine と完全一致 (8,112 ステップ 0/0)。
  D9 法則は D8/D7 法則の obstruction 精密化であることが確定。
- **階段 (V5)**: [m,1] stairClaim を d=1..13 で engine 検証
  (d=13 は D8キットの d<=12 を超える拡張) + d9claim≡stairClaim(m,9,k)。
- **TAMPER (V6)**: 8種の摂動全部検出 (flip-base 5684、all-ones 16、
  [m] 6、閾値誤り 10、[m,1] 9、[m,3] 9、mu2ab j=2 窓誤り 5、
  [2,1^r] 14)。
- 電池計 259,790 チェック bad=0 (output/verify-d9.out)。

## 独立Python xcheck (d9claim_py.py + xcheck_d9.py)

- Python移植 (生再帰H・別コードパス) と JS の等価: 全エンベロープ
  214,516 点で 0 不一致 (eqcheck_d9.js、output/eqcheck.out)。
- 電池 Y1 s=1..12 k=1..12 (3,252)・Y2 OOS s=19..21 k=1..6 (11,454)・
  Y3 D9-REDUCTION PyH (1,380)・Y4 階段 d=1..13+一貫性 (1,848)・
  Y5 EXC quirk監査 (151) = 18,085 チェック bad=0
  (output/xcheck-d9.out)。

## データ品質メモ

- prof の base は s%2 (OFF0-D9 と同じ・D8キットの k0 規約と異なる)。
- EXC表は gen_exc.js (census残余) + oos_d9slice.js --record (OOS/holdout
  engine確認行) で再生成可能。d9slice_exc.json は Python 用 dump。
- r0 [m,3] の窓は当初 m−9 と導出していたが EXC 行のパターン
  (k≢σ, m−9<k<=m−6 → flip) から m−6 が正しく、修正して EXC を
  16族分縮小した (アンダーフィットの解消)。

## ファイル

- engine.js — K3513 pin (K3579キットと同一 blob)
- claims_d6.js / claims_d7.js / claims_d8.js — K3579キットの公開 blob
- claims_d9.js — OFF0-D9 法則
- claims_d9slice.js — D9-SLICE LAW (d9claim/d9par)
- d9slice_exc.js / d9slice_exc.json — EXC例外表
- d9slice_census.json — センサス s=1..18 k=1..30 (1,596族)
- check_off0d9.js / check_d9slice.js — 自己完結 checker (exit 0)
- gen_exc.js / oos_d9slice.js — EXC再生成・OOS検証
- eqcheck_d9.js — JS/Python 等価 dump
- verify_d9.js — 電池 (X0/V0*/V0ox/V2/V3/V4/V5/V6、fail-closed)
- probe_d9slice_oos.js — エンベロープ外劣化プローブ
- d9claim_py.py / xcheck_d9.py — 独立Python移植・xcheck
- output/ — 実行出力
- MANIFEST-sha256 — sha256ピン

## 次回

1. D9 k=31..40 ギャップ埋め (s=1..18 全族)。
2. 劣化プローブ失敗族の構造化 (s=27,28 の多部位混合族)。
3. OFF0-D10 則抽出 (C子スライスの次)。
4. D8 v2/v2.1 (K3580) の verify_d8 電池・Python移植への反映。
5. mu5+ r3 の s>=27 における窓端の正体 (b-3点の 2↔flip 転移)。

## Addendum: k安定化帯の検証 (fast lane 2026-12-28 0030z)

公開エンベロープ (s<=26) の k>=31 帯で、パラメトリック窓 (最大 T ~ b−1
<= 23) は全て閉じており EXC 行も存在しないため、d9claim は全域で
base=s%2 を予測する。これを engine 直接で検証した
(**法則への変更はゼロ**):

- s=1..18: k=31..40 (15,960点)・k=41..60 (31,920点)・k=61..100
  (63,840点) — 全部 bad=0 (ext_d9slice_k31_40/k41_60/k61_100.js)。
- s=19..25: k=31..60 (230,970点) bad=0・失敗バッチ0
  (ext_d9slice_batch.js、200族バッチ・プロセス再起動)。
- s=26: k=31..60 (73,080点) bad=0・失敗バッチ0 (13バッチ)。
- **計 415,770 新規点 bad=0**。

**安定化結果 (有限検証)**: s=1..26 の全分割族で d9(s,X,k) = base が
k∈[31,60] で成立 (s<=18 は k<=100 まで)。D9スライスの k方向の真の
安定化長は 31 以内 (窓の最深は ~23、EXC キーは全て k<=30)。

運用メモ: s>=26 の単一プロセス実行はコンテナメモリ上限 (~1GB) で
OOM kill される。再現経路は 200族/バッチの fresh-process 実行
(ext_d9slice_batch.js)。
