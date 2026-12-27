---
id: K3509
title: "全1トークン族残余ゲームの閉形式 CF(k,z,R) (proved) — 全称成立 (k=1,2は補題A/B・k>=3は型機械による(FP)全称確認)・merge閾値z=k+1・2s法則・tail法則"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "all-ones residual closed form (2026-12-27): THEOREM that for ALL k>=1, z>=0, R>=0, H(R;(1^k);z) = CF(k,z,R) where CF is the explicit piecewise closed form of cf.js (z=0 derived row / merge rows z>=k+1 equal to the K0832 single-token high regime / odd rows z=2j+1<=k split by k parity with step-4 zero bands / even rows z=2j<=k with alternating mod-4 odd band, far-2 at R=2k-2j+1, and k-parity even rules). Proof: k=1,2 by PROVED lemmas A/B (recursion identity with the single-token form v, R-induction); k>=3 by the universal type machine (2026-12-27 universal-proof experiment): the fixed-point identity (FP) CF(k,z,R)=mex{CF(k-1,z+1,R-1), 1^CF(k,z-1,R-1)} holds for ALL k>=1,z>=1,R>=1 via finite cell decomposition (threshold families K=k+c/J=2j+c/W=2k-2j+c, w:=k-2j comparisons bounded by Cmax=7, cells (parent type, w exact or w mod 4 bucket with w>=32, j mod 4, j=0 split, child-type split, z-case), member shifts (k0+8n, j0+4n) with full residue coverage, sweep R<=maxT+60 with machine-asserted offset ranges), machine-checked on 325 cells / 733 members / 82,128 points bad 0, pattern validation unexplained 0, cross-member cell-invariance agreement 32,160 matches 0 conflicts, tamper battery 3/3 detected. Structure corollaries: 2s law (z odd: odd R<=q(k); z even 2<=z<=k: odd R<=z-1 plus far-2 at 2k-z+1; z=0: none), merge threshold exactly z=k+1 (z>=k+1 rows equal v(k,z,·), 239,190 pts bad 0; z=k rows diverge from v for all k=3..20), tail law (eventually k mod 2, row-specific thresholds). Evidence: 1,150,000+ machine points bad 0 across V0a/V0b engine cross-checks (10,200 + 762 pts), V1 CF-vs-engine census (285,420 pts), V2 CF-only mex fixed point (79,100 pts), V3 large-k shells (77,843 pts), V6/V7 single-token comparisons (72,842 + 239,190 pts), V4 fail-closed tamper battery (7 perturbations all detected), V5 byte-identical determinism, U0 universal type machine (82,128 pts + engine cross 7,847 pts + random spot 300,000 pts with w up to 2,992)"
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
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/cf.js
  role: verifier
  note: 閉形式CFのbyte一致コピー (git blob 1e15a6bd57600d0f7871e992b3fb6d72cbbea14b・上記正本と同一)
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/engine.js
  role: verifier
  note: 生エンジンのbyte一致コピー (git blob 563e361faff9935ce7f96d607923a7c2905f5a5a・上記正本と同一)
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/universal.js
  role: proof
  note: 型機械本体 (L3-L6機械表明・セル分解325・(FP)全掃引・パターン検証・cross-member一致検証・改ざん電池3種・fail-closed)
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/report.md
  role: proof
  note: 全称証明の正本記録 (L1-L6・機械実測値・信頼の境界・結論)
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/output/audit.json
  role: data
  note: 型機械の実測値正本 (ALL-PASS・agreement 32,160一致0衝突・engine交差・spot 300,000点)
- path: research/experiments/vertical-fiber-all-ones-universal-proof-20261227/z0.js
  role: verifier
  note: z=0行の独立明示形の導出実装と検証器 (CF vs 導出形 112,200点 bad 0)
- path: research/log/2026-12-27-all-ones-residual-closed-form.md
  role: log
  note: 実行記録 (選定・閉形式抽出プロセス・境界錯誤の修正・出版記録)
- path: research/log/2026-12-27-all-ones-universal-proof.md
  role: log
  note: 全称証明の実行記録 (選定・機械構築・教訓・出版記録)
scope: >-
  κ=1残余ゲームH(R;X;z)の全1族X=(1^k)について、f(k,z,R)=H(R;(1^k);z)が
  明示的閉形式CF(k,z,R) (cf.js正本) と全 k>=1・全 z>=0・全 R>=0 で一致するという
  定理 (proved)。k=1,2は補題A/B (再帰恒等による手証明)、k>=3は型機械による
  (FP) 不動点恒等式の全称確認 (セル分解で有限掃引が全(k,z,R)を被覆) により
  全称成立。構造系として (1) 2s法則: z=0では2は存在せず、z奇数<=kでは奇数
  R<=q(k)、z偶数2<=z<=kでは奇数R<=z-1に加えて孤立した遠方の2 R=2k-z+1、
  z>=k+1では奇数R<=q(k)。(2) merge閾値の正確性: z>=k+1で全1族は単一トークン
  x=kの値v(k,z,·)と完全一致し (239,190点 bad 0)、k>=3ではz=k行はvとdiverge
  するため閾値は厳密にz=k+1。(3) tail法則: 各行は最終的にk mod 2で定数化
  (閾値は行型ごとに明示)。標準11×11の空盤・二石rootは範囲外かつUNKNOWNの
  まま。一般X (混合トークン|X|>=3) は範囲外。
evidence: >-
  電池 (node・決定的・2回実行でaudit JSON byte-identical): (1) V0a: 専用キーmemo H vs
  構造的トークン多重集合キーH2 (独立mex実装) 10,200点 bad 0。V0b: memoなし素朴再帰
  Hraw (空ファイバーshortcutなし) 762点 bad 0。(2) V1: CF vs H k=1..20・z=0..70・
  R=0..200 285,420点 bad 0 (発見センサス120,414点 (census.js再生成) でも全一致)。
  (3) V2: CF-only mex不動点 CF(k,z,R)=mex{CF(k-1,z+1,R-1), 1^CF(k,z-1,R-1)} を
  k=1..40・z=0..k+8・R=0..2k+16 で79,100点 bad 0。(4) V3: k=41..64
  全域+k=100,200,500・z∈[k-8,k+8]・R<=2k+16 77,843点 bad 0。(5) V4: fail-closed
  改ざん電池 (far位置±2・tail偶奇反転・帯端-2・2s閾値-2・交互帯位相反転・merge閾値+2)
  7種全て検知。(6) V6: CF vs K0832 v (k=1,2) z=0..120・R=0..300 72,842点 bad 0。
  (7) V7: merge行 CF=v k=1..20・z=k+1..70 239,190点 bad 0・z=k境界はk=3..20全行
  divergence。(8) U0 型機械 (universal.js): (FP) をセル分解で全称確認。
  L1削減補題 (手) によりf=CFは(FP)全称成立から従う。L2閾値族 (手・cf.js直接読み)、
  L3比較補題 (Cmax=7・Wmax=31機械計算)、L4セル (325セル・構造と値のセル不変性)、
  L5被覆 (メンバー733・(k0+8n,j0+4n)シフト・m∈{0,1,2},n∈{0,1}掃引で全
  (セグメント,残差) を被覆・シフトメンバーcut<4はJ-famのみ機械表明)、
  L6掃引範囲 (R<=maxT+60・オフセット範囲K[-1,4]/J[-1,6]/W[-5,3]機械表明・
  tail余裕>=57)。実測: 掃引82,128点 (FP)違反0・パターン破壊0・cross-member
  (セグメント,R mod 4)→値 一致32,160件衝突0・engine交差7,847点 bad 0・
  ランダムspot 300,000点 (w〜2,992) bad 0・改ざん電池3種全検知
  (298/54/32違反)・決定性byte-identical。(9) z0: z=0行の独立明示形
  (手場合分け・k偶数はR≡1 mod 4かつR<=2k-3で1、k奇数は3分割) を
  CFと照合 k=1..300・遠方込み112,200点 bad 0。補題A/Bは手証明 (再帰恒等・R帰納法)
  であり有限実験に依存しない。check.py/build.py未実行 (慣例開示)。
---

# 全1トークン族残余ゲームの閉形式 (proved)

## 命題

全 k>=1, z>=0, R>=0 で H(R;(1^k);z) = CF(k,z,R) (明示閉形式・正本 cf.js)。

## 証明

- 補題A: f(1,z,R)=v(1,z,R) ∀z,R (再帰が完全に同一のためR帰納法で全称)。
- 補題B: f(2,z,R)=v(2,z,R) ∀z,R (v(1,·)のz>=1不変性 (K0832高レジーム) と
  z=0の個別確認 mex{1}=mex{2}=0 によりR帰納法で全称)。
- 削減補題L1 (手): f=CF は不動点恒等式 (FP)
  CF(k,z,R)=mex{CF(k-1,z+1,R-1), 1^CF(k,z-1,R-1)} (z>=1) の全称成立から
  R帰納法で従う (R=0・k=0・z=0行は定義的・空ファイバーは手確認)。
- k>=3 (型機械): (FP) をセル分解で全称確認。閾値は K=k+c / J=2j+c /
  W=2k-2j+c 族 (L2・手)、比較は全て w:=k-2j vs 定数 (Cmax=7・機械)、
  セル (親タイプ, w [正確 or w>=32のw mod 4], j mod 4, j=0分割, 子分割,
  zケース) でセグメント構造と (セグメント, R mod 4)→値 が不変 (L4)、
  メンバー (k0+8n, j0+4n) シフトで全残差を被覆 (L5)、掃引 R<=maxT+60 が
  全変化点を余裕>=57で含む (L6)。機械実測: 325セル・733メンバー・82,128点
  (FP)違反0・パターン破壊0・cross-member一致32,160件衝突0・改ざん電池3種
  全検知。L2の分岐列挙の完備性が手に残る唯一の仮定 (過少収集はパターン
  検証がfail-closedで捕捉)。

## 構造系 (定理の一部・詳細はreport.md)

1. 2s法則 (遠方の2 R=2k-z+1 を含む)。
2. merge閾値は厳密に z=k+1 (z>=k+1で単一トークンx=kの値と一致、z=kでdiverge)。
3. tail法則 (最終定数 k mod 2・行型別閾値)。
4. z=0行の独立明示形 (z0.js): k=1は全R>=1で1。k偶数は
   R ≡ 1 (mod 4) かつ R <= 2k-3 のとき1、他0。k奇数 (k>=3) は
   R偶数が R<=k-1で0・R>=k+1で1、R ≡ 1 (mod 4) は1、
   R ≡ 3 (mod 4) は R<=2k-3で0・R>=2k+1で1 (手場合分け+112,200点機械照合)。

## 検証

115万点超の機械照合 bad 0 (V0a/V0b/V1/V2/V3/V6/V7/U0)・改ざん電池
7+3種全検知・決定性byte-identical。詳細は各 report.md と audit JSON。
