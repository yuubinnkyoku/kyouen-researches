---
id: K3523
title: "FAR-FORM INDUCTION: K3522残り2開放問題が単一帰納 PE(s)⟸PE(s-2) で決着 (Theorem J・全称proved by assembly+帰納)・has-1非全1族の行s-1/s-2/s-3遠方構造の完全確定 (i)-(vi)・無条件補題 rho(s+1)=1・sigma(s)≠0 (全has-1・全1族込み)・全1族z=sum行法則"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "THEOREM J (2026-12-27 0945z, PROVED universal by assembly + s-induction): for EVERY has-1 non-all-ones multiset X (1 in X, |X|>=2, not all 1s), s=sum(X)>=4: [s even] (i) H(u;X;s-2)=0 for ALL u>=s, (ii) H(R;X;s-3)<>1 for ALL R>=s-1, (iii) H(u;X;s-1)=0 for ALL u>=s+1; [s odd >=5] (iv) H(u;X;s-2)=1 for ALL u>=s+1, (v) H(u;X;s-3)<>0 for ALL u>=s, (vi) H(u;X;s-1)=1 for ALL u>=s+2. UNCONDITIONAL LEMMAS (ALL has-1 incl all-ones, s odd >=3): (vii) rho(s+1)=1, (viii) sigma(s)<>0. This closes BOTH open problems K3522 left: tau-avoid-1 (s even, universal) and sigma-far (s odd, universal), hence the entire K3522 single-condition chain, and fully determines the far structure of rows s-1/s-2/s-3 of every has-1 fiber (together with K3522 SZ/OM and K3519 U-window). INDUCTION SKELETON (every reduction step uses ONLY proved pieces, and every child value is additionally machine-verified pointwise): PE(s):=(i) <== BE(s):=(ii) [A-child: rho-row of X_a sum t=s-1 odd: v=t via Theorem U z+1, v=t+1 via vii(t), v>=t+2 via VI(t); all-ones X_a via CF; B-child: pre-merge row of Z: has-1 => PM-EXACT-UNIVERSAL (K3521), 1-free => PM-NEAR (K3519) + Theorem F (K3511); C-child: 1 XOR tau(u-1)<>0 via BE(s)] <== PO(s-1):=(iv) [A-child of tau row at R>=s+1: sigma-row of X_a = 1 via PO(t); all-ones deviation sub-case at R=s+1: A=0 and B=rho_Z(t+1)=vii(t)=1] <== RHO0(s-2):=(iii) + BO(s-1):=(v) <== PE(s-2) + RHO0(s-2) <== PE(s-2) [RHO0(s) <== PE(s) via uniform formula rho(u)=mex{1, 1 XOR sigma(u-1)} with A=PM(t,.)=1 (PM-EXACT) and B=c_s=PM(s-1,.)=1 (MERGE-GENERAL + C-PM, s even so no exception point); BO(s) A-child = sigma-row of X_a = 0 via PE(t), all-ones t+3 deviation sub-case B=rho_Z=0 via RHO0(t); BO(s) B-child all-ones sub-case at u=s+3 via RHO0(t)]. VI(s):=(vi) <== PO(s) [A=PM(t,.)=0 far + all-ones z=sum row (CF); B=c_s=PM(t,.)=0 (C-PM, exception point u-1=s excluded); C=1 XOR sigma(u-1)=0 via PO(s)] => children {0,0,0} => rho=1. vii/viii: PROVED UNCONDITIONALLY (outside the induction): viii B-child = pre-merge row of Z at PM(t,t)=0 (PM-EXACT / PM-NEAR); vii children A=PM(t,t+1)=2 (PM-EXACT; all-ones via CF), B=c_s(s)=0 (C-PM exception point, load-bearing), C=1 XOR sigma(s)<>1 via viii. DEPENDENCY GRAPH closes to the SINGLE induction PE(s) <== PE(s-2) (s even >=6; odd-track claims PO/BO/VI at s reduce to PE(s-1)), with base PE(4) <== proved pieces only (PE(2)/RHO0(2) vacuous: no non-all-ones has-1 family of sum 2; BO(3)/PO(3)/BE(4)/PE(4)/VI(3) from U + vii(3) + CF (incl. the t=2 sigma-row exception: NO t+3 deviation, all values 0 for v>=2) + K0832 + PM-NEAR/Theorem F). ALL-ONES AUXILIARY LAWS (all CF=K3509 instances, machine R15/R18): rho row (z=t-1): t even = body (lad1_0) EXACTLY (no deviation), t odd single deviation 1->2 at v=t+2; sigma row (z=t-2): t odd single deviation 1->0 at v=t+1, t even (t>=4) single deviation 0->2 at v=t+3, t=2 NO deviation; z=sum row (z=t): H(w;1^t;t)=0 (t even) / 1 (t odd) for w>=t+2, and H(t+1;1^t;t)=2 (t even). ERRATUM-CONSISTENT: K3521's uniform formula rho(u)=mex{1,1 XOR sigma(u-1)} in {0,2} applies to the s-EVEN A=B=1 case (RHO0); the s-odd VI case has A=B=0 children giving rho=1 - no conflict. Machine: 377k pts bad 0 (F far forms s=4..18 complete 74,981 + FS spots s=19..22 170,744 + R reduction children s=4..16 complete 111,633 + C0 ladder 3,648 + R15 all-ones 1,206 + R17 VI-children s=5..15 13,736 + R18 zsum/vform 455 + BASE s=3 layer 90 + X engine-vs-raw 713), TAMPER 8/8 detected (incl. T8: overgeneralizing sigma==0 to all-ones fails at exactly the 5 all-ones sigma=2 points), independent Python cross-implementation 6,112 pts bad 0 + direct py-js grid cross 36,001 pts bad 0, deterministic byte-identical audit (sha256 de1e7c43...)"
relations:
- type: extends
  target: K3522
  note: 残り2開放問題 (s偶 tau-avoid-1 全称・s奇 sigma 遠方全称) を単一帰納で決着し、SZ/OM単一条件鎖を閉じた
- type: depends_on
  target: K3519
  note: 定理U (窓端値・A子のv=t境界)・PM-NEAR (1-free B子近傍)・MERGE-GENERAL (B子merge値)
- type: depends_on
  target: K3521
  note: PM-EXACT-UNIVERSAL (has-1 pre-merge行=PM全域) がA子 (常にhas-1) とB子 (has-1 Z) の値の根拠。均一式 (ERRATUM訂正版) がRHO0の組み立て
- type: depends_on
  target: K3520
  note: C-PM恒等式 (例外点 (s奇,u=s) がviiのB子=0としてload-bearing)・定理OE
- type: depends_on
  target: K3511
  note: 定理F (far-zone値域・K3519以降無条件) が1-free B子の遠方値域
- type: depends_on
  target: K3509
  note: 全1族CF (proved) が全補助法則 (rho/sigma逸脱・z=sum行・t=2例外) の正体
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (|Z|=1のB子・c_sの正体)
- type: related
  target: K3502
  note: lad1_0 (d=0 ladder) が全1族rho行 (t偶) のbody完全一致の比較対象 (R15)
- type: related
  target: K3503
  note: lad1_1 (d=1 ladder) が全1族sigma行のbody比較対象
artifacts:
- path: research/experiments/far-form-induction-0945z-20261227/verify.js
  role: verifier
  note: 主検証器 (F/FS/R/C0/R15/R17/R18/BASE/X/TAMPER・fail-closed・決定的)。約37.7万点 bad 0・改ざん8種全検知
- path: research/experiments/far-form-induction-0945z-20261227/report.md
  role: proof
  note: 正本記録 (Theorem J完全手証明・帰納骨格・全1族補助法則・基底・限界)
- path: research/experiments/far-form-induction-0945z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (別コード経路・生再帰)。6,112点 bad 0
- path: research/experiments/far-form-induction-0945z-20261227/output/audit.json
  role: data
  note: verify.js実測値正本 (ALL-PASS・2回実行byte-identical・sha256 de1e7c43...)
- path: research/experiments/far-form-induction-0945z-20261227/output/xcheck.txt
  role: data
  note: Python交差検証正本 (6,112点 bad 0)
- path: research/experiments/far-form-induction-0945z-20261227/output/verify.stdout.txt
  role: data
  note: 実行ログ (全電池PASS・TAMPER全検知)
- path: research/experiments/far-form-induction-0945z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (K3522キットとsha256一致 865b2f71...)
- path: research/experiments/far-form-induction-0945z-20261227/vtoken.js
  role: verifier
  note: K0832閉形式vの転写 (K3522キットとsha256一致 0be18a3d...)
- path: research/experiments/far-form-induction-0945z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (K3522キットとsha256一致 cc006de0...)
- path: research/experiments/far-form-induction-0945z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルsha256正本
- path: research/log/2026-12-27-far-form-induction.md
  role: log
  note: 実行記録 (帰納発見経緯・mex方向の再確認lesson・次課題)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1族の遠方構造に関する増分: (1) Theorem J
  (非全1族の行s-1/s-2/s-3遠方の6主張 (i)-(vi)・全称・帰納組み立てでproved)、
  (2) 無条件補題vii/viii (全has-1・全1族込み・s奇)、
  (3) 単一帰納 PE(s)⟸PE(s-2) の骨格と基底PE(4)の部品還元、
  (4) 全1族補助法則 (rho/sigma逸脱位置・z=sum行・t=2例外・すべてCFのインスタンス)、
  (5) K3522の両開放問題の決着とSZ/OM単一条件鎖の完了。
  有限機械確認はs<=18完全+s<=22スポット+子値窓 (u方向の全称性は帰納法が担う)。
  11×11空盤・二石rootは範囲外かつUNKNOWNのまま (慣例不変)。
evidence: >-
  機関: node決定的電池 (F 74,981点・FS 170,744点・R 111,633点・C0 3,648点・R15 1,206点・
  R17 13,736点・R18 455点・BASE 90点・X 713点・TAMPER 8種全検知、fail-closed・2回実行
  byte-identical・audit.json sha256 de1e7c43...) + 独立Python実装 (xcheck.py 6,112点 bad 0・
  生再帰別コード経路) + Python/JS直接交差 (36,001点 bad 0・全has-1族 s=4..11・全行)。
  手証明: report.md (各還元ステップの子値と根拠部品を明記・依存グラフ・基底ケース)。
