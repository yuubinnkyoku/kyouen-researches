---
id: K3509
title: "全1トークン族残余ゲームの閉形式 CF(k,z,R) (conjecture) — |X|>=3最初の標的・遠方の2・merge閾値z=k+1・2つのproved補題 (k=1,2は単一トークン真理)"
kind: proposition
status: conjecture
topics: [grundy, residual-games]
aliases:
  - "all-ones residual closed form (2026-12-27): conjecture that for ALL k>=1, z>=0, R>=0, H(R;(1^k);z) = CF(k,z,R) where CF is the explicit piecewise closed form of cf.js (z=0 derived row / merge rows z>=k+1 equal to the K0832 single-token high regime / odd rows z=2j+1<=k split by k parity with step-4 zero bands / even rows z=2j<=k with alternating mod-4 odd band, far-2 at R=2k-2j+1, and k-parity even rules). Includes two PROVED lemmas by recursion identity: f(1,z,R)=v(1,z,R) and f(2,z,R)=v(2,z,R) for all z,R (so k=1,2 rows are single-token truth, machine-confirmed 72,842 pts). Structure corollaries: 2s law (z odd: odd R<=q(k); z even 2<=z<=k: odd R<=z-1 plus far-2 at 2k-z+1; z=0: none), merge threshold exactly z=k+1 (z>=k+1 rows equal v(k,z,·), 239,190 pts bad 0; z=k rows diverge from v for all k=3..20), tail law (eventually k mod 2, row-specific thresholds). Evidence: 765,000+ machine points bad 0 across V0a/V0b engine cross-checks (10,200 + 762 pts), V1 CF-vs-engine census (285,420 pts), V2 CF-only mex fixed point (79,100 pts, k<=40, R<=2k+16 covering all band boundaries of self+children), V3 large-k shells (77,843 pts, k=41..64,100,200,500), V6/V7 single-token comparisons (72,842 + 239,190 pts), V4 fail-closed tamper battery (7 perturbations all detected), V5 byte-identical determinism"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v(x,z,R) (proved)。補題A/Bでk=1,2行がvと再帰恒等により全称一致。merge行z>=k+1はv(k,z,·)の高レジームと一致
- type: related
  target: K3502
  note: 2トークン全y閉形式 (proved)。全1族k=2は補題Bで2トークン族(x,y)=(1,1)の真理と一致し、|X|=1→2→全1の桁がつながる
- type: related
  target: K3504
  note: 族0ボディ=単一トークン橋。全1族のmerge閾値z>=k+1は2トークンmerge規則 (x<=z-y-1) の全1インスタンスと整合
artifacts:
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/cf.js
  role: verifier
  note: 閉形式CF(k,z,R)の正本実装 (全ケース明示・期待値固定検査の対象)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/verify.js
  role: verifier
  note: 主検証器 (V0a/V0b 2エンジン交差・V1 CF vs engine・V2 CF-only mex不動点・V3 大型shell・V4 fail-closed改ざん電池7種・node実行全PASS)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/verify2.js
  role: verifier
  note: V6/V7追補検証器 (CF vs K0832 v: k=1,2全box・merge行全box・z=k境界divergence)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (verify2.jsが使用)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/engine.js
  role: verifier
  note: 生残余ゲームエンジン (memo H・独立memo Hraw・空ファイバーshortcutなし)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/census.js
  role: data
  note: 発見センサス生成器 (k=1..14, z=0..60, R=0..140 の120,414点・決定的・node census.jsでbyte再現可能・生データはサイズのためrepo外)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/report.md
  role: proof
  note: 正本記録 (命題・明示形・補題A/B手証明・構造則・電池・スコープ注記)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/output/audit.json
  role: data
  note: 主検証器の実測値正本 (V0..V4・全bad 0・改ざん電池結果含む)
- path: research/experiments/vertical-fiber-all-ones-residual-closed-form-20261227/output/audit2.json
  role: data
  note: V6/V7追補の実測値正本 (CF vs v・merge境界)
- path: research/log/2026-12-27-all-ones-residual-closed-form.md
  role: log
  note: 実行記録 (選定・閉形式抽出プロセス・境界錯誤の修正・出版記録)
scope: >-
  κ=1残余ゲームH(R;X;z)の全1族X=(1^k)について、f(k,z,R)=H(R;(1^k);z)が
  明示的閉形式CF(k,z,R) (cf.js正本) と全 k>=1・全 z>=0・全 R>=0 で一致するという
  命題 (conjecture・反例不在の強い有限証拠付き)。k=1,2に限れば補題A/B (再帰恒等に
  よる手証明・proved) により単一トークン閉形式v(k,z,R)と全称一致する。構造系として
  (1) 2s法則: z=0では2は存在せず、z奇数<=kでは奇数R<=q(k)、z偶数2<=z<=kでは
  奇数R<=z-1に加えて孤立した遠方の2 R=2k-z+1、z>=k+1では奇数R<=q(k)。
  (2) merge閾値の正確性: z>=k+1で全1族は単一トークンx=kの値v(k,z,·)と完全一致し
  (239,190点 bad 0)、k>=3ではz=k行はvとdivergeするため閾値は厳密にz=k+1。
  (3) tail法則: 各行は最終的にk mod 2で定数化 (閾値は行型ごとに明示)。標準11×11の
  空盤・二石rootは範囲外かつUNKNOWNのまま。一般X (混合トークン|X|>=3) は範囲外。
evidence: >-
  電池 (node・決定的・2回実行でaudit JSON byte-identical): (1) V0a: 専用キーmemo H vs
  構造的トークン多重集合キーH2 (独立mex実装) 10,200点 bad 0。V0b: memoなし素朴再帰
  Hraw (空ファイバーshortcutなし) 762点 bad 0。(2) V1: CF vs H k=1..20・z=0..70・
  R=0..200 285,420点 bad 0 (発見センサス120,414点 (census.js再生成) でも全一致)。
  (3) V2: CF-only mex不動点 CF(k,z,R)=mex{CF(k-1,z+1,R-1), 1^CF(k,z-1,R-1)} を
  k=1..40・z=0..k+8・R=0..2k+16 で79,100点 bad 0。CFと両子の帯境界は全て2k+4以下
  なので各(k,z)で全Rの不動点が従うが、(k,z)の全称性は含まない。(4) V3: k=41..64
  全域+k=100,200,500・z∈[k-8,k+8]・R<=2k+16 77,843点 bad 0。(5) V4: fail-closed
  改ざん電池 (far位置±2・tail偶奇反転・帯端-2・2s閾値-2・交互帯位相反転・merge閾値+2)
  7種全て検知。(6) V6: CF vs K0832 v (k=1,2) z=0..120・R=0..300 72,842点 bad 0。
  (7) V7: merge行 CF=v k=1..20・z=k+1..70 239,190点 bad 0・z=k境界はk=3..20全行
  divergence。補題A/Bは手証明 (再帰恒等・R帰納法) であり有限実験に依存しない。
  check.py/build.py未実行 (慣例開示)。
---

# 全1トークン族残余ゲームの閉形式 (conjecture)

## 命題

全 k>=1, z>=0, R>=0 で H(R;(1^k);z) = CF(k,z,R) (明示閉形式・正本 cf.js)。

k=1,2 では補題A/B (proved・再帰恒等) により CF=v (K0832単一トークン閉形式) が
全称成立する。k>=3 は conjecture。

## 証明済み補題

- 補題A: f(1,z,R)=v(1,z,R) ∀z,R (再帰が完全に同一のためR帰納法で全称)。
- 補題B: f(2,z,R)=v(2,z,R) ∀z,R (v(1,·)のz>=1不変性 (K0832高レジーム) と
  z=0の個別確認 mex{1}=mex{2}=0 によりR帰納法で全称)。

## 構造系 (conjectureの一部・詳細はreport.md)

1. 2s法則 (遠方の2 R=2k-z+1 を含む)。
2. merge閾値は厳密に z=k+1 (z>=k+1で単一トークンx=kの値と一致、z=kでdiverge)。
3. tail法則 (最終定数 k mod 2・行型別閾値)。

## 検証

765,000点超の機械照合 bad 0 (V0a/V0b/V1/V2/V3/V6/V7)・改ざん電池7種全検知・
決定性byte-identical。詳細は report.md と audit JSON。
