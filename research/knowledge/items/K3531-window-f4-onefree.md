---
id: K3531
title: "WINDOW F4: 1-free族の窓+4クラス分裂 (2∉X→0 / 2∈X→2(z%2)・z帰納で全称証明)・1-free窓ラダー一般形の否定 (k>=4で最小トークン依存)・分裂開始パターン予想 (最小トークンm・k=2mで分裂)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "WINDOW F4 (2026-12-27 1050z, PROVED universal by z-induction): for EVERY 1-free family X (1 not in X, |X|>=2), s>=5, z in [0,s-5]: [2 not in X] H(z+4;X;z)=0; [2 in X] H(z+4;X;z)=2(z mod 2). Children: A-child (a_i>=3) = F3(z)=1 (1-free child), A-child (a_i=2, only when 2 in X) = W3(z)=2((z+3) mod 2) (the 2->1 move CREATES a 1, dropping the child family into has-1 territory — the exact mirror of the K3529 W4 class split, whose 1-free-side trigger is '2 in X'); no B-child; C-child = 1 XOR F4(z-1) (same-class induction). NEGATIVE RESULT: the naive general 1-free ladder H(z+k;X;z)=(k-2) mod 2 is FALSE from k=4 (probe counterexample X=(4,2), z=1, H=2 vs expected 0); the class split starts at the smallest token. OBSERVATION (conjecture, machine data m<=3, k<=6): for 1-free families with minimum token m>=2, H(z+k;X;z)=(k-2) mod 2 holds for all k<2m (z in [0,s-k-1]) and the ladder splits at k=2m — m=2 splits at k=4 (this item), m=3 splits at k=6 (probe: -|3|T2 z odd -> 2), m>=4 intact through k=6; proving it requires the split value of the (m-1)-family at window 2(m-1), a recursively deep structure (next-session material). Machine: 18,279 pts bad 0 (G0 engine-vs-raw / G1 F3 regression s=4..14 complete / G2 F4 both classes s=5..16 complete z in [0,s-5] / G3 endpoint spots s=17..20), TAMPER 3/3 detected (T1 113, T2 321, T3 392), deterministic byte-identical audit (sha256 3193a233...), independent Python cross 243 pts bad 0 (s<=9 complete + s=10..14 spots). 1-free window pattern so far: F2=0 (K3529 W2), F3=1 (K3530), F4 class-split (this item); F5+ splits deepen (next axis '3 in X' observed at k=6)"
relations:
- type: depends_on
  target: K3529
  note: W2 (1-free値0)・W3 (A子の2→1転落先の値 2((z+3)mod2))
- type: depends_on
  target: K3530
  note: F3 (A子の1-free子族の値 1)。F4はF3の直系の続編
- type: related
  target: K3513
  note: 1-free族のband。F2/F3/F4はband下端の普遍窓部分を構成
artifacts:
- path: research/experiments/window-f4-1free-1050z-20261227/report.md
  role: proof
  note: 手証明正本 (F4の2クラス証明・一般形の否定・分裂パターン予想・限界)
- path: research/experiments/window-f4-1free-1050z-20261227/engine.js
  role: verifier
  note: 生残余ゲームエンジン (公開ピンと sha256 一致 865b2f71...)
- path: research/experiments/window-f4-1free-1050z-20261227/vtoken.js
  role: verifier
  note: K0832 単一トークン閉形式の転写 (公開ピンと sha256 一致 0be18a3d...)
- path: research/experiments/window-f4-1free-1050z-20261227/cf.js
  role: verifier
  note: K3509 全1族 CF の転写 (公開ピンと sha256 一致 cc006de0...)
- path: research/experiments/window-f4-1free-1050z-20261227/f4verify.js
  role: verifier
  note: 主検証器 (G0..G3・TAMPER 3種・決定性。18,279点 bad 0)
- path: research/experiments/window-f4-1free-1050z-20261227/xcheck.py
  role: verifier
  note: 独立 Python 生再帰クロス検証 (243点 bad 0・fail-closed)
- path: research/experiments/window-f4-1free-1050z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/experiments/window-f4-1free-1050z-20261227/output/audit.json
  role: data
  note: 主検証器の実測値正本 (byte-identical・sha256 3193a233...)
- path: research/experiments/window-f4-1free-1050z-20261227/output/verify.stdout.txt
  role: data
  note: 主検証器の stdout 正本
- path: research/experiments/window-f4-1free-1050z-20261227/output/xcheck.txt
  role: data
  note: 独立検証の stdout 正本
- path: research/log/2026-12-27-window-f4.md
  role: log
  note: 実行記録 (F3→F4→一般形の否定→分裂パターンの流れ・3セッション連続のxcheckスポット混入バグ)
scope: >-
  κ=1残余ゲーム H(R;X;z) の1-free族の窓ラダー。(1) Theorem F4:
  1-free族の窓+4を2クラス閉形式で全称決定 (2∉X→0 / 2∈X→2(z%2))。
  (2) 否定結果: 1-free窓ラダーの素朴な一般形 (k-2)%2 はk>=4で偽。
  (3) 予想: 最小トークンmの族はk<2mで(k-2)%2、k=2mで分裂
  (m<=3・k<=6の機関データ)。has-1側のW4クラス分裂 (K3529) との
  対称構造 (A手の転落 2→1 が分裂の起点)。標準11×11の空盤・二石rootは
  範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2回実行で audit JSON byte-identical):
  G0 engine-vs-raw 2エンジン交叉 bad 0。G1 F3回帰 (s=4..14完全)。
  G2 F4両クラス (s=5..16完全・z∈[0,s-5])。G3 端点z=s-5スポット
  (s=17..20)。総計18,279点 bad 0。TAMPER 3種全検知 (T1 113・
  T2 321・T3 392 各違反)。決定性: audit.json 2回実行 byte-identical
  (sha256 3193a2335d352cc723a82875b54140b7efad971945f82c81ba2411c465392cb9)。
  独立検証: xcheck.py (Python生再帰・別コードパス) 243点 bad 0
  (s<=9完全+s=10..14スポット・F3回帰+F4両クラスミラー)。
