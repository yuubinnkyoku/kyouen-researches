# rsa-observed-k2205-k2206-crossratio-xcheck-1700z-20261212 — K2205/K2206 RSA 観測の第二第三者検証（交叉比・軌跡検証）

1600zセッションが出版した RSA ジャミング観測キット2本

- `research/experiments/parabola-zerosum-20261212/`（K2205・放物線盤）
- `research/experiments/eisenstein-rsa-20261212/`（K2206・Eisenstein菱形盤）

に対する第三者検証（検証者: 1650z長期レーン・出版セッションと独立）。
1400zレーンの `rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212`
（blob SHA照合・再実行byte-compare・Bareiss独立禁止四点カウンタ）とも独立で、
本キットはその未カバー領域を埋める:

1. **幾何**: 第5の実装（Q(√3) 正確交叉比）による共円・共線判定。
2. **軌跡**: RSA 過程そのもの（増分 blocked 集合のロジック）を、
   from-scratch 独立過程との**試行単位の要素比較**で検証。
3. **放物線の零和等価**: sum==0 ⇔ 共円 を n=8..20 で**全列挙**で確認。

両 item とも `status: observed` のまま（本検証は決定性・再現性・過程の
正しさの確認であって、定理化ではない）。

## 検証者の独立実装

`scripts/xcheck_indep.py` は Q(√3) 係数の複素数における正確な交叉比による
共円・共線判定を実装する: 4点が一般円（円または直線）上にある ⇔
CR = (z1−z3)(z2−z4)/((z1−z4)(z2−z3)) が実数 ⇔ Im(P·conj(Q)) = 0
（P=(z1−z3)(z2−z4), Q=(z1−z4)(z2−z3), |Q|²>0）。これは以下の4実装と
コード・経路を共有しない:

1. 放物線 primary（sum==0、t座標での零和）
2. 放物線 independent（4×4 整数行列式、一般化円）
3. Eisenstein primary（整数行列式 det[i²+ij+j², 2i+j, j, 1]）
4. Eisenstein independent（Q(√3) 垂直二等分線 Cramer 外心）

RSA 過程の独立実装は from-scratch で状態を共有しない:

- 放物線: 各ステップで placed の全三重組（distinct）を列挙して blocked 集合を
  再構築（published は増分: 新石 s について旧 placed の全ペア a,b で
  −(a+b+s) を追加）。三重組の distinct 性の誤り（重複要素を許す偽 blocked）が
  あれば軌跡が要素不一致として検出される。
- Eisenstein: 独立交叉比 quad リストから各点の「他3点集合」リストを構築し、
  候補ごとに部分集合判定（published はビットマスク `mask & t == t`）。

rng は published と同一の消費パターン（盤順 {8,12,16,20,30,40} / {4,5,6,7,8}、
全盤で単一チェーン、各ステップ `rng.choice` 1回、候補は同一の盤順）で
連鎖させ、試行ごとのサイズ配列を**要素単位**で比較する。published 過程は
`rsa_parabola.py` / `rsa_eis.py` から verbatim 転写し、その要約統計
（mean/stdev/min/p05/median/p95/max、float 含む）が出版 `rsa.json` と
完全一致することも各盤で確認（`pub_stats_reproduce=True`）。

## 結果（全軸 PASS・0 fails）

- **X0 輸送**（`output/output_bytecompare.txt`）: geom.py・RSA スクリプト
  4ファイルの git blob SHA1 が GitHub main と一致。
- **X0b 決定的再実行**（seed 20261212）: 両キット `rsa.json` が sha256 pin と
  byte-exact（放物線 1.8s、Eisenstein 2m35s）。
- **X1 幾何**（`output/output_stage1.txt`）:
  - 放物線: 交叉比共円 ⇔ sum==0 が n=8,12,16,20 は**全列挙**
    （104/362/870/1714 forbidden quads）、n=30,40 は各20000サンプル（seed 12345）
    で **0 mismatch**。
  - Eisenstein: 交叉比 quad **集合**が published primary と n=4..8 で完全一致
    （142/642/2250/6317/14066）。n≤6 は kit independent（外心法）とも完全一致。
- **X2 放物線 RSA 軌跡**（`output/output_stage2.txt`）: 全6盤 13,000 試行が
  published 過程と from-scratch 独立過程で**要素完全一致**
  （全盤 first_divergence=None）。published 要約統計も全盤完全再現。
- **X3 Eisenstein RSA 軌跡**（`output/output_stage3.txt`）: 全5盤 10,700 試行が
  独立 quad による from-scratch 過程と**要素完全一致**。初回10試行/盤は
  独立述語による安全性（禁止 quad の非包含）と極大性（盤外点の全ブロック）も
  直接検証（published は 2試行/盤）。
- **X4 数値主張**（`output/output_bytecompare.txt`）: item/README の
  mean/sd/min/max/分位点・禁止四点数・K₇≥13/K₈≥16 下界・log-log 傾き 0.547
  （「約0.55」）・標準誤差 0.018..0.124（「0.02〜0.12」）、すべて整合。
  K2206 のアンカー K=7,10,12 / s=5,5,6（n≤6）は K2181 タイトルと一致。

## 所見（cosmetic、裁定に影響なし）

1. K2205 item の J/√n 表記で n=16 は 2.79 だが、正確な平均 11.137 からは
   2.7843 → 2.78（表示値 11.14 からの丸め順の差）。傾向の主張には無影響。
2. 検証者の初期実装は複素共役を Q(√3) 共役（√3 の符号反転）と書き間違え、
   放物線側で偽陽性（n=8 で 38 mismatch）を出した。Eisenstein 側では点の
   y 成分が純 √3 係数のため偶然正しく動作していた。修正後全軸 PASS。
   教訓: 独立実装が「たまたま正しく動く」箇所と「壊れる」箇所を分ける
   アンカー例（unit circle・放物線 sum0・非共円の3点例）を最初に通すべき。

## 再現

```
python3 xcheck_indep.py 1   # 幾何（放物線+Eisenstein） 約3分
python3 xcheck_indep.py 2   # 放物線 RSA 軌跡比較 約10s
python3 xcheck_indep.py 3   # Eisenstein RSA 軌跡比較 約9分
```

sha256 は MANIFEST-sha256.txt 参照。

## エピステミック状態

- 11×11 空盤: **UNKNOWN**（本キットは観測の検証のみ）。
- K2205/K2206 は observed のまま。
