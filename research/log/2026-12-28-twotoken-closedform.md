# 2026-12-28 2トークン族閉形式 (定理 DT, K3645) — 高速レーン 1400z セッション続き

## 経緯

- 14:19Z 開始時点の main tip は cc59b349 (K3643)。前回の ST (K3643)・AO (K3641) に次ぐ
  閉形式として 2トークン族 X=(a,b) に着手。engine から行列サンプルを掃引し、
  主域 (d ≥ 1) の 3 例外構造 (主族 e=z+1、小e族 e=t=z−2d、corner s=z) と
  過剰在庫域 (d ≤ 0) の (n,z,b) 還元を発見。law.py で engine と 0 違反
  (主域 z≤17, d≤21, a≤25、過剰在庫 n≤25, z≤25, b≤29、ランダム 2,500 セル)。
- 14:35Z 時点で main tip は 34cad289。K3644 は別レーン (定理 DS) が使用済みのため
  本項目は **K3645** に採番。「Theorem TT」も K2669 が使用済みのため定理名は **DT** に変更。
- ttcheck.py (proof kernel 法、K3641/K3643 と同一手法) を構築:
  - CHECK B: 主域 2,436,672 セル (z≤36, d≤56, a≤48) 恒等式 **0 不一致**
    (特徴量 4,723 種)、過剰在庫 91,184 セル (n≤40, z≤40, b≤14, e∈{0,1,2,3,4,6,9,14})
    **0 不一致** (870 種)。
  - CHECK C: 被覆プローブ 1,059,701 セル (広域構造化 + ランダム 40,000)、
    **新特徴量 0 件**・不一致 0。
  - CHECK A: 生 engine 交差 24,050 セル 0 不一致。
  - CHECK D: tamper 検出 (過剰在庫 484 セル、主域 corner 76 セル)。
  - RESULT: **ALL PASS** (output/output_ttcheck.txt)。
- 系の数値確認 (engine 直): C1 z=0 偶数 R 値 2 不在 (3,228 セル 0 違反)、
  C1b z=0 過剰在庫の値 2 ローカス = n 奇 ∧ b=(n−1)/2 (1,548 セル 0 違反)、
  C2 シフト対称性 (11,340 セル 0 違反)、C3 DS 安定域整合 (5,280 セル 0 違反)、
  C4 z=0 主域純パリティ (2,280 セル 0 違反)。

## 教訓・判断

- kernel 構築中に 1 件のバグ: 過剰在庫 C子の R−1=0 の値を 0 と実装していた
  (正しくは 1 XOR H(0) = 1)。閉形式側ではなく kernel 側のバグだった。
  R=0 境界の扱いは AO/ST より多い (A/B子 0、C子 1) ため、kernel の opts 構成は
  今後も境界から書くのが安全。
- 過剰在庫域の恒等式は d に依存しない (補題 O2) ため、掃引は (n, z, b, e-類別)
  で足りる。主域は 17 組特徴量で飽和 (probe で新特徴量 0 を確認して初めて証明完成)。
- z=0 行は主域のみ純パリティ。過剰在庫域の z=0 は値 2 を持ちうる
  (n 奇 ∧ b=(n−1)/2、例: H(3,(2,1),0)=2)。ただし R は奇数なので
  NO-ALL2 (偶数 R) には影響しない。z=0 過剰在庫を「パリティ」と思い込む
  誤りを 1 回回避した (engine 直確認が効いた)。

## 出版

- experiment kit: research/experiments/twotoken-closedform-1445z-20261228/
  (PROOF-DT.md, ttcheck.py, engine.py, law.py, output/output_ttcheck.txt, MANIFEST-sha256)
- knowledge item: research/knowledge/items/K3645-twotoken-closed-form.md (status: proved)
- 採番時点で K3645 は main 上空き (search_commits で K3645..K3648 0 件を確認)。

## 次の候補 (高速レーン)

1. 3トークン族: 子の閉性が壊れる (A子で (a−1,b,c) は 3トークンだが B子で
   2トークンに落ちる) ため、DT を基底にした 3トークン閉形式の探索
   (generic 還元 DT-5 が一般 k トークンで成り立つか)。
2. NO-ALL2 一般 X: z=0 でトークン数 ≤ 2 は解決済み。3トークン z=0 の
   センサス掃引 (偶数 R で値 2 があるか) で窓の実態を測る。
3. 過剰在庫域の一般 X: W の (n,z,b) 還元・シフト対称性が一般 X で
   どう一般化するか (min トークン・s(X) で書けるか)。

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
