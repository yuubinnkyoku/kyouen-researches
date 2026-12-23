# trace が説明する configuration counts の分散 (新ゴール round 33 / 丸 386–388, 2026-12-24)

round 33 は 25 類の trace t による条件付き平均 E[X_S|t] と相関比 η² を
Haar / q=2 で計算した (K3110)。trace は X_S の分散の大きな部分を非線形に説明する。

## K3110: trace-conditional variance (trace_conditional_variance.py)

| S | Haar η² | q=2 η² | Haar R²_lin |
|---|---:|---:|---:|
| lines27 | .7729 | .8331 | 1/2 |
| ds36 | .3127 | .4943 | 0 |
| tri45 | .3654 | .4120 | 0 |
| sixers72 | .5027 | .7370 | 1/4 |
| int135 | .6628 | .6303 | 1/7 |
| skew216 | .6737 | .8719 | 1/9 |
| pairs351 | .7396 | .8289 | 1/7 |
| flags135 | .6628 | .6303 | 1/7 |
| sixerline432 | **.8853** | **.9672** | 4/25 |
| dsline432 | .8853 | .9672 | 4/25 |

- exact 値: sixerline Haar 2014/2275, q2 47077/48675; lines Haar
  86984375/112540428, q2 2117862323/2542130640; ds Haar 8798102/28135107;
  tri Haar 41123105/112540428; sixers Haar 15874/31577。
- **trace は X_S の分散の 31–89% (Haar), 41–97% (q=2) を説明**;
  sixerline/dsline 最大、ds36 最小。
- **線形 R² はずっと小さい** (ds/tri Haar 0; lines1/2; sixers1/4;
  sixerline4/25) ⇒ trace との関係は強く非線形。
- q=2 は int135/flags135 を除き Haar より η² 大。
- conditional mean E[X_S|t] を全 trace 値で保存; flags=int,
  sixerline=dsline が全 regime で一致。
- 検証: eta2 expected (Haar/q2), eta2≥R², flags=int, sixerline=dsline,
  ds/tri Haar R²=0 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3070/K3065 と整合)。

## 検証・数値

- **908 ゲート 0 失敗** (前回 905 + ETATRACE 3)、**585 テスト OK** (前回 582 + 3)。
- K3110 validation エラー 0。
- 新規 K: **K3110**。
- 新規 script: `trace_conditional_variance.py`;
  出力: `output/trace_conditional_variance.{json,log}`,
  `output/run_round33_checks.log`。
- 注: 当初 K3108 として push したが、他レーンの
  `K3108-oddq-zkill-oddcase-universal.md` 等と衝突して K3109 に再採番;
  さらに他レーンの `K3109-oddq-tangent-t-formula.md` 追加により、
  最終的に **K3110 へ再採番** (自分のファイル・参照のみ更新; 他レーンは変更せず)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 他の class 不変量 (order 等) による分散分解; trace 条件付き分布の完全形。
2. 中心 idempotents の明示行列 / class sums; 11 incidence maps が生成する部分代数。
3. v1,v2 の意味/Gram 189, exterior/symmetric lattice 不変性の理由, g の意味/37 の起源。
4. C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近,
   g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `trace_conditional_variance.py`
- `output/trace_conditional_variance.{json,log}`, `output/run_round33_checks.log`
- K: `research/knowledge/items/K3110-trace-conditional-variance-eta2.md`
