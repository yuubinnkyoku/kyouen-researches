# 2026-12-13 0434z 長期レーン: 0410z fastlane キットの第三者検証（XCHECK-0434Z）

0434z セッション第2弾。第1弾（eq23 xcheck・commit 16457117）に続き、
0410z 高速レーンが出版した `parabola-b1-bigint-1e8-0410z-20261213`（K2235）・
`parabola-d-structure-0410z-20261213`（K2233）の数値主張を出版キット
コード不使用の独立実装で検証した。検証中に main は 02d03726（0410z レーン
による K2233/K2234/K2235 item 出版）まで進んだことを確認し、amend は
この最新 main に対して行った。

## 1. 結果: 45 check 全 PASS・出版物への誤りなし

- **Part 1（21 check・`xcheck_part1.py`）**: n_b(k)=(C(k,3)+k−1)//2 を
  出版アンカー3点から一意特定。survivor k=115,965,452 の
  D=13,447,985,477,737,052=2²×11×7001×43,656,053,933（因数分解・
  Miller-Rabin）・奇素因数3個・Smax=57,982,726・CRT 根類8個中
  [0,Smax] 内ちょうど1個 = 10,614,118・Q 全53桁・Theorem C 形式
  (N(2k−5)|p)=1（3素因数）・Theorem B を k=4..299,999・Theorem A 帰結を
  k=4..2,000 で再現。
- **Part 2（16 check・`xcheck_part2.py`）**: QR 単独 kill **5106**・
  QR-pass **2392**（k≤10⁴・7498 b1 盤）完全一致。brute-force 全 S 掃引
  （Smax=6(n−1)/(k(k−3))・K2226 erratum 由来）で生存 **12盤** の
  (S,Q) が cal.log と全桁一致・kill 7486 一致。出版 cands は全て
  pin-rule parity Q≡S (mod 2) を満たすことを機械確認。
  survivor 115,965,452 を j-scan（S²=c+jD′ 完全平方判定）でも再現
  （S=10,614,118・Q 全桁一致・第2系統）。
- **V-H（3 check・`xcheck_newwindow.py`）**: 新窓 [94906268,10⁸] の
  5,093,733 b1 盤を独立 j-scan 実装で全走査（32.5s）。**51 progress 行・
  FINAL kills=3,820,300・生存0 が new.log と完全一致**。
- **V-I（5 check・`xcheck_calwindow.py`）**: 較正窓 [4,10⁷] の
  7,499,998 b1 盤を同実装で全走査（61.4s）。**18 SURVIVE 行
  （S 候補・Σt² 全桁）・100 progress 行・FINAL kills=7,499,980・生存18 が
  cal.log と完全一致**。

よって K2235 の掃引主張（較正窓18盤一致・新窓閉鎖・b1 境界盤 4≤k≤10⁸ で
k=4 を除き完全閉鎖）は第4系統の独立確認、K2233 の Theorem A/B/C と
QR kill 力測定は独立再現となった。

## 2. 検証側バグ2件（開示・出版物への影響なし）

1. **Tonelli-Shanks c2←b² 更新漏れ**（Part 1）: 0250z レーン開示と同一。
   runaway guard + r²≡cc assert で修正。
2. **pin rule parity 条件の見落とし**（Part 2・重要な擬陽性）: 初回パスは
   D | N+2A·S² のみ判定し k=232 が偽の13番目の生存盤として現れた
   （S=40・Q=27,443,895,880,615 は D | N+2A·S² を満たす本物の合同式解）。
   出版 `b1sweep.py` の kill rule を確認すると parity 条件
   **Q ≡ S (mod 2)**（t²≡t (mod 2) ⟹ Σt²≡Σt=S は自明な必要条件）が
   含まれており、k=232 の解は Q 奇数・S 偶数で不成立 → **出版の kill は
   正当**。`analyze_k232.py` が解析を記録。合同式の可解性と parity は
   独立な条件であることを示す好例（k=232 は v₂(g)=2 < v₂(D)=6 の
   even-D′ 盤だが、k=8/16/56 等の even-D′ 生存盤との差分は parity）。

## 3. 出版

- キット: `research/experiments/parabola-b1-bigint-d-structure-thirdparty-xcheck-0434z-20261213/`
  （README・scripts 6・output 4・pubdata 2・MANIFEST-sha256）。
- K2233・K2235 に independent_check 追記（第4系統の第三者検証として）。
- K2234（budget-2）は本検証の範囲外。chain_assembly_1e8（台帳・単調性・
  アンカー表）は独立再検証せず（最終アンカー値 n_b(10⁸) のみ Part 1 で再現）。

## 4. 並走状況

- n34/n35 k=9 探索は両プロセス生存・進行中（05:21Z 時点:
  n34 nodes=5,122,152,538・n35 nodes=2,963,808,683・いずれも
  found=false・exceeded=false・limit=2×10¹⁰・ckpt 鮮度1分以内）。
  回収は次回以降。
- 11×11 空盤は **UNKNOWN のまま**。本検証は放物線盤の計数下界の確認で
  勝敗を決めない。check.py/build.py 未実行（repo checkout なし・慣例開示）。
