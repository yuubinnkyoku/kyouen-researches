---
id: K1926
title: "7×7 の12石極大安全行の完全列挙: 19,106軌道・152,776配置・ρ分割{1:18634, 2:472}・τ=5が21点・b=13が4点 — 2026-10-17予備測定（19,097軌道）の反証とK1924登録depthNodes予測の的中、7×7行表はk=10, 11を残すのみ"
kind: proposition
status: computed
topics: [maximal-safe, exhaustive-enumeration, rho-census, n7]
aliases: [n7 k12 row, 7x7 k12 row enumeration, 19106 orbits tau five 21 points]
relations:
- type: depends_on
  target: K1903
  note: 検証済み全列挙ソルバsearch2.js（k13行で同一コマンド二重実行により決定論確立済みの同一blob）
- type: related
  target: K1924
  note: 7×7行表のk=13行（244軌道）・depthNodes予測の登録元・本項はその一つ下の行で予測が的中
- type: related
  target: K1923
  note: 7×7行表の容量行k=14（2軌道・全配置ρ=2）
- type: related
  target: K1919
  note: 7×7行表のk=9行（162,015軌道・全軌道ρ=1）
- type: related
  target: K1917
  note: ρ/minb/τ/bセンサス定義と行体系へのk12行の追加
- type: related
  target: K1918
  note: guard二分法。k12行でも3同一性が成立・例外族サイズ5が初出現
artifacts:
- path: research/experiments/n7-k12-row-20261209/output/maximal_n7_k12.json
  role: data
  note: 行結果（19,106証人・軌道ヒストグラム{4:18,8:19088}・152,776配置・depthNodes・prunes・TS pack）
- path: research/experiments/n7-k12-row-20261209/output/rho_n7k12.json
  role: data
  note: ρ/minb/τ/bセンサス+guard・hard点・τ=5明示的hitting set（TS独立実装）
- path: research/experiments/n7-k12-row-20261209/output/ts_verify_k12.log
  role: verifier
  note: TSサンドボックス独立検証の実行記録（pass1カタログマスク・pass2センサス・pass2c guard・pass3重み付き）
- path: research/experiments/n7-k12-row-20261209/run/prod_n7_k12.log
  role: source
  note: 完全探索の生ログ（PROG行・DONE行・19,106証人）
- path: research/experiments/n7-k12-row-20261209/scripts/independent_ts_verify.js
  role: verifier
  note: TS検証と同一アルゴリズムのnode版スクリプト（実行は次回・メソッド文書）
scope: >-
  標準7×7盤・q=4共円ゲームの12石極大安全配置行（容量K_7=14の二つ下の行）の
  完全列挙とρ/minb/τ/b・guard構造の確定。有限盤の全数結果。
---

## 命題（有限確定値）

7×7盤の12石極大安全配置は**ちょうど19,106個のD4軌道**（うち18軌道はサイズ4=
安定化群位数2・19,088軌道はサイズ8=位数1）で**合計152,776配置**。
探索: 22,477,148節点・2,485.3秒・prunes F=540,206 skip=243,518 force=0 width=0
canon=10,343,476 U=0・depthNodes [1,10,171,2397,25930,204481,1099717,3711197,
7116237,6896789,2934998,463379,21841]・leaves=19,106=witnesses=19,106
（到達葉はすべて極大）。

**2026-10-17予備測定「k=12は19,097軌道」を反証**（実測+9）。k=13行の
244軌道は予備測定と一致した（K1924）が、k=12行は予備測定の精度限界が
現れた例として記録される。

**K1924セッションlog登録済みのdepthNodes予測が両部とも的中**: 深さ0..10が
k=13/14行と完全一致・深さ11は463,397より小さい463,379（−18）。予測は
「F-boundが深さ≤9で発火しない限り」という条件節付きで、k=12ではF-bound発火
540,206回（k=13行の9,109回）と桁違いに多いが配列は一致した（発火深度分布は
ログから直接取れないため観測事実のみ主張・機械的説明の精密化は次回課題）。

## ρ・τ・b構造（新規データ）

- **ρ軌道ヒストグラム {1:18,634, 2:472}**: k=13行{1:173,2:71}に続く2つ目の
  混合行。ρ≥2軌道比率はk=12で2.47%・k=13で29.1%・k=14で100%と
  上位行ほど単調に増加（k=9行は0%）。
- **minb軌道 {1:12,603, 2:6,292, 3:211}**（minb=4軌道は不在。k=13行には
  3つあった）。
- **τ分布（19,106代表×37空点=706,922点）{1:72,374, 2:339,478, 3:274,249,
  4:20,800, 5:21}・b最大13（b=13点は4点）**。**τ=5は21点**（k=13行の8点を
  上回る。τ=5の2D初出現はk=13行・k12行が2例目）で、すべて明示的
  5-hitting setで厳密確認（例: 代表310点8はb=10・hitting=[0,1,2,7,10]）。
  τ>5は不在。b=13点は4点（k=13行の1点を上回る）。
- K1918二分法と整合: τ=1の72,374点はG≠∅・τ≥2の634,548点はG=∅。
  |G|ヒストグラム {0:634,548, 1:51,252, 3:21,122}（|G|=2は0回）。

## guard構造

- **K1918 addendum 2の3同一性がk12行でも成立**: b=1点 ≡ |G|=3点 = 21,122・
  τ=1点 ≡ センサス = 72,374・no-τ1軌道 ≡ ρ≥2軌道 = 472。
- universal guardを持つ軌道は0。
- ρ≥2軌道（472軌道）のhard点分類: disjoint pairを持つhard点16,934点に加え、
  **どの2つも交わる（総交わり空）blocking triple族を持つhard点が530点**
  （k=13行の24点を大幅に上回る）・族サイズ {3:394, 4:122, 5:14}・
  合併サイズ {6:404, 7:126}。**族サイズ5は行センサスで初出現**
  （k=13行までは最大4・K1918 addendumの例外4タイプ分類はτ=2限定なので
  族サイズ5の点のτ・タイプ分類は次回課題）。

## 検証スタック（本セッションはTS独立実装1系・標準スタックは次回）

- 完全列挙はsearch2.js（k13行で二重実行により決定論確立済み・本dirのblobは
  sha256一致）による。実行環境のbashツール恒久障害によりnode/pythonが
  実行不能だったため、標準スタック（verify_maximal_row.js・rho_census.js・
  verify_rho_census.py）は本セッション未実行。
- 代わりにVibe TSサンドボックスの独立実装（scripts/independent_ts_verify.js
  が同一アルゴリズム）で検証: pass1 カタログマスク検証（19,106証人すべて
  安全+極大・D4正準形distinct 19,106・ヒストグラム一致）・pass2 カタログ不使用
  の整数同次座標センサス（全集計・τ=5の明示的hitting set確認）・pass2c guard
  （3同一性）・pass3 軌道サイズ重み付きヒストグラム。
- 次回課題: 標準3実装の実行と一致確認・pack_result.py再実行による
  maximal JSONのキー順一致確認・search2.js同一コマンド再実行による
  決定論確認（k13と同じ二重実行）。

## 行表の現状

7×7行表（s_7=7・K_7=14）: k=7: 2軌道・k=8: 3,722軌道・k=9: 162,015軌道・
**k=12: 19,106軌道（本項）**・k=13: 244軌道・k=14: 2軌道。
残る未確定行はk=10, 11。

## エピステミック状態

- 本項は有限盤（7×7・k=12行）の完全列挙による確定値。k=10, 11行への外挿なし。
- 検証は探索器+TS独立実装1系（標準スタック未実行・上記の通り開示）。
  有限全数の主張は探索器の完全性（K1903の校正履歴）に依存する点は
  k=13行（K1924）と同一。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。
