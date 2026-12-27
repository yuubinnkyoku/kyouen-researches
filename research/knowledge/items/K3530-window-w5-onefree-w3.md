---
id: K3530
title: "WINDOW W5 + 1-FREE W3: 窓ラダー窓幅5の完全決定 (5クラス閉形式・端点z=s-6まで)・1-free族の窓+3普遍値1 (新補題F3・z帰納)・単一トークン窓+3=1 (K0832ケース)・W4クラス分裂のW5への遺伝構造"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "WINDOW W5 + 1-FREE W3 (2026-12-27 1035z, PROVED universal by z-induction + assembly of K3529 pieces): LEMMA F3 (NEW, proved by z-induction): for EVERY 1-free family X (1 not in X, |X|>=2), z in [0,s-4]: H(z+3;X;z)=1 (A-child = 1-free W2 value 0, no B-child, C-child = 1 XOR 1 = 0; the 1-free window pattern is (...,0,1)). SINGLE-TOKEN W+3: v(x,z,z+3)=1 (z in [0,x-5]) and boundary v(a,a-4,a-1)=1 (a>=6), both K0832 proved-form cases. THEOREM W5: for every non-all-ones has-1 family X, s>=6, z in [0,s-6] (INTERIOR AND ENDPOINT; unlike W2/W3/W4 the B-child conditions all hold with margin at the endpoint): (i) ones>=2 and X not in {(3,1^k),(2,2,1^k)} => H(z+5;X;z)=1; (ii) X=(3,1^k) or (2,2,1^k) => 2((z+1) mod 2); (iii) X=(a,1) => 0; (iv) X=(a,b,1), b>=3 => 0; (v) X=(a,2,1) => 2((z+1) mod 2). Children: A-child = W4(z) on the sum-(s-1) child family (generic 2((z+4) mod 2) / deviating 1), B-child = W3(z+1) (has-1: 2((z+4) mod 2)) or 1-free F3(z+1)=1 or single-token v=1, C-child = 1 XOR W5(z-1). STRUCTURAL READING: the W5 deviating classes are EXACTLY the families whose A-child hits the W4 deviating value 1, i.e. ones=1 plus (3,1^k) (3->2) and (2,2,1^k) (2->1) — the K3529 W4 class split is inherited verbatim one window up; classes (ii)/(v) take 2((z+1) mod 2) from the interplay A=1 vs B=2((z+4) mod 2). All-ones W5 values are CF (K3509) cases (cross-checked s=7..14, no explicit form stated). Machine: 19,253 pts bad 0 (E0 engine-vs-raw / E1 1-free W3 s=4..14 complete / E1b single-token x=6..30 / E2 W5 generic s=7..14 complete z in [0,s-6] / E3 (3,1^k),(2,2,1^k) k=3..12 / E4 ones=1 three classes / E5 all-ones vs CF), TAMPER 5/5 detected (T1 312, T2 673, T3 719, T4 922+457), deterministic byte-identical audit (sha256 f5582d8f...), independent Python cross 622 pts bad 0. OPEN: W6 (window+6) unexplored (B-child becomes W4(z+1), class split expected to deepen), 1-free W4 (F4) unproved, z=s-5 onward unexplored, all-ones W5 explicit form left as CF reference"
relations:
- type: depends_on
  target: K3529
  note: W2/W3/W4 (A子=W4(z)・B子=W3(z+1)/W2の値・1-free W2値0)。W4のクラス分裂がW5の逸脱クラスを決める
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (窓+3値1・境界値v(a,a-4,a-1)=1。(iii)クラスのB子)
- type: depends_on
  target: K3509
  note: 全1族CF (E5交叉・全1族W5値の参照先)
artifacts:
- path: research/experiments/window-w5-1free-1035z-20261227/report.md
  role: proof
  note: 手証明正本 (F3・ST3・W5の5クラス証明・端点議論・限界)
- path: research/experiments/window-w5-1free-1035z-20261227/engine.js
  role: verifier
  note: 生残余ゲームエンジン (公開ピンと sha256 一致 865b2f71...)
- path: research/experiments/window-w5-1free-1035z-20261227/vtoken.js
  role: verifier
  note: K0832 単一トークン閉形式の転写 (公開ピンと sha256 一致 0be18a3d...)
- path: research/experiments/window-w5-1free-1035z-20261227/cf.js
  role: verifier
  note: K3509 全1族 CF の転写 (公開ピンと sha256 一致 cc006de0...)
- path: research/experiments/window-w5-1free-1035z-20261227/w5verify.js
  role: verifier
  note: 主検証器 (E0..E5・TAMPER 5種・決定性。19,253点 bad 0)
- path: research/experiments/window-w5-1free-1035z-20261227/xcheck.py
  role: verifier
  note: 独立 Python 生再帰クロス検証 (622点 bad 0・fail-closed)
- path: research/experiments/window-w5-1free-1035z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/experiments/window-w5-1free-1035z-20261227/output/audit.json
  role: data
  note: 主検証器の実測値正本 (byte-identical・sha256 f5582d8f...)
- path: research/experiments/window-w5-1free-1035z-20261227/output/verify.stdout.txt
  role: data
  note: 主検証器の stdout 正本
- path: research/experiments/window-w5-1free-1035z-20261227/output/xcheck.txt
  role: data
  note: 独立検証の stdout 正本
- path: research/log/2026-12-27-window-w5.md
  role: log
  note: 実行記録 (W5探索・B子=W3(z+1)の正体特定・期待値パリティの逆転バグ・xcheckスポット混入バグ・端点拡張)
scope: >-
  κ=1残余ゲーム H(R;X;z) の窓ラダー窓幅5。(1) 補題F3: 1-free族の窓+3
  普遍値1 (z帰納・新規)。(2) 単一トークン窓+3=1 (K0832ケース)。
  (3) Theorem W5: 非全1 has-1族の窓+5を5クラス閉形式で完全決定
  (generic 1 / (3,1^k)・(2,2,1^k)・(a,2,1) は 2((z+1)mod2) /
  (a,1)・(a,b,1) b>=3 は 0)、端点z=s-6まで成立。(4) 構造読み:
  W4のクラス分裂 (K3529) がそのまま1つ上の窓に遺伝する。
  依存はすべて既証部品 (K3529 W2/W3/W4・K0832 v・K3509 CF)。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2回実行で audit JSON byte-identical):
  E0 engine-vs-raw 2エンジン交叉 bad 0。E1 1-free W3 (s=4..14完全・
  z∈[0,s-4])。E1b 単一トークン窓+3 (x=6..30・z∈[0,x-5])。
  E2 W5 generic (s=7..14完全・z∈[0,s-6])。E3 (3,1^k)/(2,2,1^k)
  (k=3..12)。E4 ones=1 3クラス。E5 全1族 vs CF (s=7..14)。
  総計19,253点 bad 0。TAMPER 5種全検知 (T1 312・T2 673・T3 719・
  T4 922+457 各違反)。決定性: audit.json 2回実行 byte-identical
  (sha256 f5582d8fe69d2e299020f124990f1a1155d43b802f9a019492be6e6226a5ce5d)。
  独立検証: xcheck.py (Python生再帰・別コードパス) 622点 bad 0
  (s<=9完全+s=10..14スポット・F3/W5全クラスミラー)。
