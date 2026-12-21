# three-row q6 delta theta 1600z — xcheck addendum 1605z（長期レーン・新規軸のみ）

検証対象: `research/experiments/three-row-q6-delta-theta-1600z-20261212/`（K2204・
3×m・q=6 欠損率定理 δ(m)=Θ(m⁻⁴)・1600zレーンが 2026-12-12 15:58Z に出版）。

本キットは **補遺（addendum）** である。検証作業中の最新 main 再取得で、並走
1615z レーンが包括第三者検証キット
`three-row-q6-delta-theta-1600z-thirdparty-xcheck-1615z-20261212`
（X1 輸送pin・X2 全part再実行・X3 Part D 幾何総当たり m≤12・X4 独立 Diophantine
列挙・X5 テンプレート式再導出+Lemma P 検査・XCHECK_Q6 OK=5 BAD=0）を出版済みと
判明したため、重複軸の出版は取りやめ、**当セッションのみがカバーする新規軸**
を出版する。重複軸の自結果は README 末尾に「独立確認」として記録するに留める。

検証日: 2026-12-12 1605Z 長期レーン。repo checkout なし（GitHub API 経由で取得・
sha256 で輸送を担保）。検証ホストは出版コンテナと別系統。

## A1（新規軸）: 反射法による幾何学的原子列挙 — N(m) 全96点を幾何系で初めて全範囲確認

`scripts/indep_q6_geom.js`（出版 q6_delta_theta.js・1615z 両 script とコード共有ゼロ）。
方法は出版・1615z とも異なる第3の系統:

- 3行から1点ずつ選ぶ triple（m³ 個）の外接円を直接計算し、円中心の反射
  x' = 2cx − x で「各行のもう一方の交点」を求める（整数性は c | Nx で判定・
  全整数演算）。6点（行形状 (2,2,2)）が盤内に揃うとき原子として収集・dedup。
  各原子は 8 triple から到達可能であり、線分と円の交点 ≤ 2 ゆえ triple が共線
  であることはない（取りこぼしゼロ）。
- **G1: 幾何 N(m) が出版 N(m) と m=5..100 全96点で一致**。出版 Part D の幾何
  総当たり（C(3m,6)・m≤12）と 1615z X4 の独立 Diophantine（全点）に加うる
  第3方法で、**幾何系では初めて全96点**をカバー（O(m³)/点で完走・全体5.9秒）。
- **G2: テンプレート集合との完全一致（m=5..12・missing=0・extra=0）**。テンプレート
  側は K2043 の式 2V²=U²+W²+8 と盤内条件（左端 ≥ 0・右端 ≤ m−1・cx2 ≡ U mod 2）
  から自力再導出。計数公式 N = Σ_{max≤m−1}(m−max) も全96点で幾何 N と一致。

## A2（新規軸）: F(10) の直接総当たり — K1667 brute 範囲 (m=5..9) を m=10 に延長

- 出版 F 表（K1667・IE クラスター展開）の直接総当たり検証は m=5..9
  （brute_3xm_q6_m5_9.json）までだった。当セッションは bitmask 総当たりで
  **m=10 を追加**: C(10,5)³ = 16,030,008 組合せの全面を原子包含判定で走査し
  **F(10) = 13,336,920 が出版値と完全一致**（output/indep_q6_geom.json の G.g5）。
  m=5..9 も再確認（F = 0, 16, 3278, 106488, 1525607・全一致）。
- 1615z キットの F 検証は Bonferroni サンドイッチ（不等式）経由のみで、
  直接総当たりによる F の厳密一致は含まない。m=10 は新規の厳密確認点。

## A3（新規軸）: Python Fraction 外接円による原子スポット検証

`scripts/spot_check_atoms.py`（第4系統・Fraction 有理外接円・JS 実装と無共有）:
A1 の反射法で得た m=5..10 の全56原子について、各6点集合が
「その外接円の盤上点全体（ちょうど6点・過不足なし）」であることを直接検証。
**SPOT_CHECK ok=56 bad=0**（output/spot_check_atoms.txt）。

## 独立確認（1615z キットと重複軸・出版取りやめ・参考記録）

- X1: 輸送 pin 4/4（README/scripts/input/output の sha256 が出版 MANIFEST と一致）。
  さらに input が K1667 出版実体 `three-row-q6-f-table-20261204/output/f3xm_q6_m5_100.json`
  と sha256・cmp ともに byte-exact（1615z X1 と同じ結論）。
- X2: 出版 script 自体を2回再実行（当ホスト）——出版 output と meta.seconds
  （wall-clock）を除き byte-exact・2回の再実行間も timing のみ相違
  （output/x2_published_script_rerun.txt）。
- G3: IE2 ペア寄与の BigInt 厳密計算・pairCount == ie_levels[2] == C(N,2)（全96点）・
  Bonferroni サンドイッチ δ₁−δ₂ ≤ δ ≤ δ₁（全96点）・D = C(m,5)³ 検査。
  d2_over_d1 の trend 値（m=10: 0.051952…・m=20: 0.0031760…・m=100: 8.4581e-6）
  が出版 output と float 完全一致。
- G4: incidence 恒等式 Σ_P c₆(P)=6N・Σ_{P<Q} c₆(P,Q)=15N・t≤2（13サンプル点・
  m=100 で maxC6P=56・maxC6PQ=8・t0/t1/t2 = 2182050/253640/27400 は出版 partE と一致）。
- G6: 供給 S(N) = 48/232/494/2456（N=100/500/1000/5000・V外側列挙）。
- G7: 入力フィールド整合（D・deficiency_frac・first_order_frac・ratio・ie_levels[1]=N）96点。

判定: **INDEP_Q6_GEOM OK=407 BAD=0（2回実行で同一）**。出版キットに欠陥なし。

## 再現

```sh
node scripts/indep_q6_geom.js        # ~6秒・input/ は出版キットの実体を sha256 pin で参照
python3 scripts/spot_check_atoms.py  # ~2秒
```

（indep_q6_geom.js は `../input/f3xm_q6_m5_100_published.json` を読む。出版キット
の input への相対パス構成を再現するか、パスを適宜指定すること。出力先は
`../output/indep_q6_geom.json`。）

## エピステミック状態

- 主定理 δ(m)=Θ(m⁻⁴) は無条件の紙証明（K2043×K2051×Lemma P×Bonferroni）。
  本キットは有限機械検証の第三者再現であり、紙証明を機械検証に置き換えるものではない。
- **11×11 空盤は UNKNOWN のまま**・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
