---
id: K3529
title: "WINDOW-LADDER + BAND-M1 CLOSED FORM: 窓ラダー定理 W2/W3/W4 (z帰納・has-1族の窓+2/+3/+4値の完全決定・W4で初のクラス分裂)・Theorem S (s奇の sigma(s)=2)・Theorem B (has-1非全1族の行s-1/s-2完全閉形式・K3514 BAND-M1崩壊の全称証明・K3511 rhō明示形の解決)・Theorem T (tau行端点の全称決定)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "WINDOW-LADDER + BAND-M1 CLOSED FORM (2026-12-27 1030z, PROVED universal by assembly of published pieces + z-induction; NO new induction beyond the ladder's own z-induction): W2: for EVERY family X (|X|>=2), z in [0,s-3]: has-1 (incl all-ones) H(z+2;X;z)=2(z mod 2), 1-free H(z+2;X;z)=0. W3: non-all-ones has-1, z in [0,s-3]: H(z+3;X;z)=2((z+3) mod 2); all-ones: 0. W4: non-all-ones has-1, z in [0,s-5] (s>=5): ones>=2 and X!=(2,1^(s-2)) => H(z+4;X;z)=2((z+4) mod 2); ones=1 or X=(2,1^(s-2)) => 1 (first class split of the ladder: the deviating classes are exactly those whose A-child is all-ones, where the W3 all-ones value 0 pushes the mex to 1). THEOREM S: s odd >=3, ALL has-1 families (incl all-ones): sigma(s)=2 and tau(s-1)=0. THEOREM B (MAIN): non-all-ones has-1, s>=3 (s=3 is X=(2,1), checked directly): row s-1 (rho) = 2(R mod 2) for R<=s-1, 1 at R=s, 1 at R=s+1, [s even] 0 / [s odd] 1 for R>=s+2; row s-2 (sigma) = 2(R mod 2) for R<=s-2, 1 at R=s-1, [s even] 0 / [s odd] 2 at R=s, [s even] 0 / [s odd] 1 for R>=s+1. Assembly: U window+edge (R<=s-1 / R<=s-2 / edges), K3523 unconditional lemma vii (rho(s+1)=1, s odd), K3523 Theorem J (iii)(vi)(i)(iv) (far), Theorem S (sigma(s), s odd; J(iv) only covers u>=s+1). This PROVES the K3514 BAND-M1 row-(s-1)/row-(s-2) collapse UNIVERSALLY (was complete machine verification s<=18 only): every non-all-ones has-1 family agrees with (s-1,1) on both rows for ALL R; the all-ones single-deviation two-form law of row s-2 is confirmed as the ONLY deviation (s odd R=s+1: 0 vs 1; s even R=s+3: 2 vs 0). It also derives the explicit form of rho-bar that K3511 left underived. THEOREM T: non-all-ones has-1: tau(s-1)=2((s-3) mod 2), tau(s)=2(s mod 2); all-ones: tau(s)=0. Children: A-child = Theorem B sigma-row of the sum-(s-1) child family at R=s-1 (generic 2((s-1) mod 2); (2,1^k) A-child is all-ones: CF(s,s-3,s-1)=2(s even)/0(s odd)), B-child = Theorem B rho-row at R=s-1 (=1) or v(a,a-1,a)=1 (K0832 single-token boundary, ones=1), C-child = 1 XOR W3(s-4); s even mex{2,1,3}=0, s odd mex{0,1,1}=2. The tau row is family-independent up to R=s; sensitivity starts exactly at R=s+1 (START RULE territory, consistent with K3516). K3516's 3-option decomposition (A-child option = lad1_1 shape, B-child option = lad1_0 shape) is thereby proved for the generic class. Machine: 167,147 pts bad 0 (X0 engine-vs-raw 7,773 / C0 v-CF cross 17,708 / B1 W2 10,253 / B2 W3 7,804 / B3 W4 6,366 / B4 S 525 / B5 explicit rows 49,610 / B6 collapse 48,482 / B7 T 1,822 / B8 K3516 options 16,076 / B9 all-ones 728), TAMPER 8/8 detected, deterministic byte-identical audit (sha256 fb3f3beb...), independent Python cross-implementation 7,073 pts bad 0 (s<=9 complete + s=10..12 spots). OPEN (untouched): K3516 START RULE universalization (C-child = row s-4 structure), K3511 far-2 count rule min>=2 slice, 1-free band (K3513), window width >=5 (H(z+5) ladder), K3514 Z0 classification"
relations:
- type: depends_on
  target: K3519
  note: Theorem U (窓パターン・窓端。W2/W3/S/BのA子・B子の普遍値) と系2 PM-NEAR (Theorem S の B子 1-free 場合)
- type: depends_on
  target: K3523
  note: Theorem J (i)(iii)(iv)(vi) (Theorem B 遠方) と無条件補題 vii rho(s+1)=1 (Theorem B の R=s+1・s奇)
- type: depends_on
  target: K3521
  note: PM-EXACT-UNIVERSAL (Theorem S の B子 = PM(s-1,s-1)=0、Z has-1 場合)
- type: depends_on
  target: K3520
  note: C-PM 恒等式 (c_s の値。Theorem S B子の背景部品)
- type: depends_on
  target: K3509
  note: 全1族 CF (W3 全1値 0・Theorem T の (2,1^k) A子 = CF(s,s-3,s-1)・全1 tau(s)=0・s=3 直接計算)
- type: depends_on
  target: K0832
  note: 単一トークン閉形式 v (Theorem T の ones=1 B子 v(a,a-1,a)=1・W4 の ones=1 B子 H(z'+2)=0 レジーム)
- type: proves
  target: K3514
  note: BAND-M1 の行 s-1 / 行 s-2 崩壊 (非全1 has-1 ⟹ (s-1,1) 一致) が全称で proved (従来 s<=18 完全機械確認)。Z0 分類は予想のまま
- type: extends
  target: K3511
  note: 未導出だった rhō (行 s-1) の明示形を閉形式で解決。行 s-2 の 2 形法則の非全1側も明示化
- type: extends
  target: K3512
  note: has-1 行 s-1 観測 (s<=14) の全称化・行 s-2 までの拡張
- type: extends
  target: K3516
  note: 3オプション分解 (A子=lad1_1形・B子=lad1_0形) が generic 類で全称 proved (Theorem B を子族に適用)。START RULE の C子 (行 s-4) は未解決のまま
artifacts:
- path: research/experiments/window-ladder-bandm1-1030z-20261227/report.md
  role: proof
  note: 手証明正本 (W2/W3/W4/S/B/T の完全な組み立て・依存順序 W2→W3→W4・S→B→T・限界・慣例開示)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/engine.js
  role: verifier
  note: 生残余ゲームエンジン (公開ピンと sha256 一致 865b2f71...)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/vtoken.js
  role: verifier
  note: K0832 単一トークン閉形式の転写 (公開ピンと sha256 一致 0be18a3d...)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/cf.js
  role: verifier
  note: K3509 全1族 CF の転写 (公開ピンと sha256 一致 cc006de0...)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/verify.js
  role: verifier
  note: 主検証器 (X0/C0/B1..B9・TAMPER 8種・決定性。167,147点 bad 0)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/xcheck.py
  role: verifier
  note: 独立 Python 生再帰クロス検証 (7,073点 bad 0・fail-closed)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/experiments/window-ladder-bandm1-1030z-20261227/output/audit.json
  role: data
  note: 主検証器の実測値正本 (2回実行 byte-identical・sha256 fb3f3beb...)
- path: research/experiments/window-ladder-bandm1-1030z-20261227/output/verify.stdout.txt
  role: data
  note: 主検証器の stdout 正本
- path: research/experiments/window-ladder-bandm1-1030z-20261227/output/xcheck.txt
  role: data
  note: 独立検証の stdout 正本
- path: research/log/2026-12-27-window-ladder-bandm1.md
  role: log
  note: 実行記録 (J+U組み立ての気づきから開始・probeバグ2件のfail-closed検出・K3524→K3529再採番)
scope: >-
  κ=1残余ゲーム H(R;X;z) の has-1 族周辺。(1) 窓ラダー定理 W2/W3/W4:
  窓+2/+3/+4 の値を族クラスごとに全称決定 (W4 で初のクラス分裂・
  逸脱類=「A子が全1族に落ちる」族)。(2) Theorem S: s奇の sigma(s)=2・
  tau(s-1)=0 (全 has-1 族込み)。(3) Theorem B: 非全1 has-1 族の行 s-1・
  行 s-2 の完全閉形式。K3514 BAND-M1 崩壊の全称証明・K3511 rhō 明示形の
  解決・行 s-2 の 2 形法則 (全1族単一逸脱) の確定。(4) Theorem T:
  tau 行端点 tau(s-1)/tau(s) の全称決定 (感度は R=s+1 から・START RULE
  領域と整合)。(5) K3516 3オプション分解の generic 全称証明。
  依存はすべて既証部品 (K3519 U・K3523 J/vii・K3521 PM-EXACT・K3520 C-PM・
  K3509 CF・K0832 v) で、新規の帰納は W2/W3/W4 内部の z 帰納のみ。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2回実行で audit JSON byte-identical):
  X0 engine-vs-raw 2エンジン交叉 7,773点 bad 0。C0 v・CF交叉 17,708点。
  B1 W2 (s=3..16完全+s=17..20スポット) 10,253点。B2 W3 7,804点。
  B3 W4 6,366点。B4 S 525点。B5 明示形 (行s-1/s-2全R) 49,610点。
  B6 collapse vs (s-1,1) 48,482点。B7 T 1,822点。B8 K3516オプション
  16,076点。B9 全1族2形 728点。総計167,147点 bad 0。
  TAMPER 8種全検知 (T1 562・T2 36・T3 742・T4 292・T5 3,728・T6 286・
  T7 6・T8 6 各違反)。決定性: audit.json 2回実行 byte-identical
  (sha256 fb3f3bebdae46eb353e434b8473df50d0ca60368cffc27f89bb7e86390f230b7)。
  独立検証: xcheck.py (Python生再帰・別コードパス・lru_cache) 7,073点
  bad 0 (s<=9完全+s=10..12スポット・W2/W3/W4/S/明示形/T/collapseミラー)。
