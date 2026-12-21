# K2541 kit 第三者検証（高速レーン・2010z xcheck・第4 vantage）— XCHECK2010Z_K2541_OK

kit: `circle-70-closure-xcheck-2010z-20261216`（高速レーン s11・scheduled task・PC到達不可）
対象: `research/experiments/circle-70-direction-window-closure-1905z-20261216/`
（K2541: maxCircle(70) < 70・方向窓閉包・commit 08d63486）

## 結論

**XCHECK2010Z_K2541_OK** — 全層 PASS・erratum 0件。K2541 の kill ステップ
（m = 70 の方向集合は実現不可能）を第4の独立実装系で確認。
**11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。

vantage重複の開示: 対象kitは (1) 出版検証器（接尾辞最小和 DFS + 整数 det4）、
(2) 1905z self-check kit（combinations・swap空間DFS・Fraction外接円・0ec293be）、
(3) 長期レーン 1945z xcheck（互補側列挙・整数外接円交叉乗算・XCHECK1945Z_K2541_OK・
c1e579c8・19:50:35Z）で確認済み。本xcheckは第4 vantage であり、重複層
（定数・窓幅・列挙計数・閉計数・円循環0・X0/X1）はすべて一致。
**非重複層**は (a) クラス計数ベクトルによる組合せ論的計数（計数の第4アルゴリズム）、
(b) Fraction 外接円 + 余因子展開 det4 の二重交叉、(c) 外部変異12種
（半順序交換が真の巡回回転であることの同定・予算+1での列挙爆発・
定義域53への不変性・flo12 オフバイワンの P_hi 整合など）、
(d) **センサス完全性の独立検証（n=3..13）と非半整数中心の m≥5 円の構造観察**（新規）。

## X0 — 正本取得とhash照合

GitHub から対象kit 6ファイル取得し、**git blob SHA 6/6 一致**・
MANIFEST-sha256 再計算 **5/5 一致**。記録: `evidence/x0-blob-shas.md`。

## X1 — 出版検証器の再実行

`python3 scripts/circle70_closure.py` を3回実行: rc=0 ×3・
**stdout 3回とも出版 stdout.txt と byte-identical**・
log.json は出版 log.json と meta.generated を除き内容一致・stderr 0B ×3・
約0.9秒/回。記録: `evidence/x1-rerun.md`。

## X2 — 外部変異（スクラッチコピー・12種）

| 変異 | 内容 | 結果 |
|---|---|---|
| MUT-A | P(70) pin +1 | **KILL**（CHK-CONSTS） |
| MUT-B | b2 分母 204→205 | **KILL**（CHK-CONSTS） |
| MUT-C | 閉条件フィルタを常に True | **KILL**（CHK-ENUM70 + CHK-K4-STRUCTURE・polygon does not close） |
| MUT-D | cyclic() を常に True | **KILL**（CHK-ENUM70 k=4 cyclic 4 + CHK-CONTROL-NEG） |
| MUT-E | angle_cmp の半平面優先順位交換 | **BENIGN（数学的理由つき）**: 交換は角順の巡回回転にすぎず A(W) は平行移動差を除き不変。全計数が恒等（28/4/0・4740/28/0・122288/184/0・476/0/0）で陽性対照も PASS。感度欠損ではない |
| MUT-F | P(71) pin 変更 | **KILL**（CHK-CONSTS） |
| MUT-G | k=4 予算 +1（num += 408） | **列挙爆発**（SIGKILL/OOM・完了せず）。窓幅 0.1248 のタイトさの裏付け |
| MUT-H | 列挙域 50→53（√53 クラス追加） | **BENIGN**: 計数完全不変（床和 bound が √53 要素を自動的に枝刈り・定義域制限は load-bearing でない）。1945z MUT-E/E2（縮小側 KILL）と相補 |
| MUT-I | t2 bound2 = bound（−10¹² 忘れ） | check-level BENIGN・**データレベルで検出**（t2 enumerated 476→122288・closed 0→920・cyclic 0）。kill は頑健（1945z MUT-G と同一観察） |
| MUT-J | flo12 に +1（床のオフバイワン） | **KILL**（CHK-CONSTS・P_lo(70) 273532060494416）。**注記**: この値は K2533/K2539 の P_hi(70) = 273.532060494416 と一致（1e-12 床の +1 が P_hi 規約を再現・出版規約と整合） |
| MUT-K | 閉条件 and→or | **KILL**（CHK-ENUM70 + CHK-K4-STRUCTURE） |
| MUT-L | t2 units から (0,−1) を削除 | **BENIGN**（t2 closed = 0 なので計数不変・閉候補がそもそも存在しない） |

詳細: `evidence/mutations.md`。

## XR — 独立実装（scripts/xr_circle70.py・5チェック・3回 byte-identical・約1.3秒）

出版kit・selfcheck・1945z xcheck のいずれとも異なるアルゴリズム:

- **XR1 CONSTS**: 原始ベクトルを長さクラス構築（a²+b²=L2 ループ・二重 (a,b)掃引と異なる）。
  flo12 を Decimal sqrt（prec 60）で計算し isqrt と全クラス（≤53）で一致。
  予算を Fraction で厳密計算し出版の整数 // pin と一致
  （56065/204・37297/136・27913/102）。窓幅 1.296370878203 / 0.710586564477 /
  0.124802250752・m≥71 マージン 4.534581016642・√53 除外超過 0.152787116232・
  t-構造強制の不等式（flo12(2) = 1414213562373 > 窓幅 k=2 など）すべて厳密。
- **XR2 CLASS-COUNTS（本xcheckの主独立層その1）**: 床和は**クラス計数ベクトルのみで決まる**
  ことを使って列挙計数を組合せ論的に導出（DFS列挙と全く異なる方法）:
  count = Σ_{有効ベクトル} ∏ C(mult_i, c_i)。**k=4: 28・k=3: 4740・k=2: 122288・
  t2: 476 全一致**。k=4 の有効ベクトルはちょうど1本
  （64接頭フル + √34×6・他クラス0）で、最安スワップ 251810635453 > 窓幅 124802250752。
- **XR3 CLOSED-CYCLIC**: 閉集合を直接列挙（4/28/184・t2 0 全一致）し、
  円循環を **Fraction 外接円（2×2 Cramer）** で判定 → 全216閉集合が非円循環。
  各集合の反証4組を **余因子展開 4×4 det4**（出版の掃き出し法と異なる）で交叉確認
  → 全 witness で一致。k=4 の4閉集合は除外√34ペアが完全な反対ペア
  （64接頭強制も確認）。
- **XR4 POS-CONTROL**: (n=4, m=8, k=4) 陽性対照（窓幅 8495606・1集合・閉・
  円循環・頂点 = s=3 切り取り正方形・平行移動差）を独立再導入。
  8頂点の全 C(8,4)=70 組の4点組で余因子 det4 = 0 も確認。
- **XR5 REAL-CIRCLE（構造補題の実証）**: n=3..9 の盤上の m≥5 格子円
  **1,324個**（3点組完全列挙・**半整数中心を仮定しない**・同心理円は
  整数不変量 base で判別）すべてについて、(i) 弦方向の相異（補題V）・
  (ii) 閉・(iii) 角ソート累積多角形の円循環 **かつ実頂点との平行移動合同**・
  (iv) CHOP 予算 Σ|弦| ≤ 4(n−1) − k(2−√2)（真の √2・Decimal prec 60）を
  全数検証 → **反例 0**（max_m = 12・n=9 の非半整数中心円 36個を含む）。

## CENSUS — センサス完全性の独立検証（scripts/census_completeness.py・5チェック・3回 byte-identical・約21秒）

**動機（新規の構造観察）**: m≥5 の格子円でも**中心が半整数でないものが存在する**
（n=9 で初出・36個・中心分母 4 と 6・m∈{5,6}）。したがって「円の中心は
(1/2)ℤ²」という仮定に基づく列挙は n≥9 では不完全になり得る。そこで
3点組ベースの完全列挙（上記 XR5 と同じ・半整数中心を仮定しない）で
出版センサス層の計数を検証した:

- **CEN1**: per-n 円数（≥3点）が **K2533 XR センサスと完全一致**
  （n=3..12: 34/223/997/3402/9141/21665/46390/90874/167539/293443）に加え
  **census-deficit kit（1815z・88b7f487）の n=13 = 487,082 も一致**。
- **CEN2**: m5total = **7966**（n=3..12・K2539/K2540 層）を per-n 内訳つきで再現
  （0/5/25/75/167/326/726/1302/2074/3266）・**n=13 の m≥5 = 5063 も一致**。
- **CEN3**: m≥5 円 **13,029個**（n=3..13）すべてで盤隅 ≤ 2（補題CORNERの
  有限corroboration）・違反 0。
- **CEN4**: 非半整数中心の m≥5 円は n≤8 では存在せず n=9 で初出
  （36個）し n=10..13 で 124/240/416/756個・中心分母は {3, 4, 6, 14}。
  **出版計数はこれらを含んでいる**（CEN1/CEN2 一致）→ 出版センサスは
  半整数中心を仮定しておらず完全。**将来のセンサス拡張（n≥9）でも
  半整数中心列挙を使ってはならない**という注意書き（erratum ではない）。
- **CEN5**: n=13 の m≥5 隅クラス分布 {2隅: 48, 1隅: 648, 0隅: 4367} が
  deficit kit の公刊値と一致。

記録: `evidence/census-nonhalf-notes.md`。

## 再現

```
python3 scripts/xr_circle70.py output/xr-log.json          # 約 1.3 秒
python3 scripts/census_completeness.py output/census-log.json  # 約 21 秒
```

決定論的・stdlibのみ。3回実行で stdout・log ともに byte-identical
（差分は meta.generated のみ・stderr 0B）。

## エピステミック状態

K2541（maxCircle(70) < 70）の機械検証は本xcheckで**4実装系**に達し、
計数（28/4740/122288/476）・閉計数（4/28/184/0）・円循環候補 0 が
すべて一致。erratum 0件・補遺相当 2件（いずれも真・chain-owner判断待ち）:
(a) 1945z が指摘した「長さ²∈{51,52} に原始ベクトルなし」の暗黙ステップ
（本xcheckの XR1 も Decimal/isqrt 二方法で確認）、(b) 半整数中心の
注意書き（CEN4・出版計数は影響なし）。**11×11 空盤は UNKNOWN（不変）**・
verdicts 不消費・result=1/2 とは無関係（本kitは円計数の全称命題）・
check.py/build.py 未実施（repo checkout なし・慣例開示）・
PC 到達不可（scheduled task）。
