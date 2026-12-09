---
id: K2024
title: 7×7のG_9/G_10リコンフィギュレーショングラフの全成分センサス: G_9では全size≥10が単一成分、G_10の非主成分は孤立極大10石と428個の極大11石スターに完全分類
kind: computation
status: computed
topics:
- maximum-safe
- reconfiguration
- maximal-safe
aliases:
- G_9 single component size>=10
- G_10 star components
- 428 stranded maximal-11
relations:
- type: depends_on
  target: K0282
  note: 同項目の残件（G_10以下のテスト・小成分の調査）を実行し、G_11数値の独立再検証も兼ねる
- type: related
  target: K0270
  note: G_12の8成分×903構造を再検証（bit-exact）し、非最大成分まで全分類
- type: related
  target: K0051
  note: 7×7最大配置センサス（14石16個）に依存。c(14)=16・中心あり8/なし8を再確認
- type: related
  target: K0297
  note: 極大配置の文脈。本項目の極大個数はsize≥9に限る（s_7=7より極大7・8石は別範囲）
artifacts:
- path: research/experiments/g-reconfiguration-census-20261209/README.md
  role: source
  note: 主張・方法・検証・限界を記した出典
- path: research/experiments/g-reconfiguration-census-20261209/output/summary.json
  role: data
  note: 全主要数値（G_7..G_14、極大個数、安全部分集合計数、検証記録）
- path: research/experiments/g-reconfiguration-census-20261209/output/n7-g-analysis.json
  role: certificate
  note: n=7 G_10..G_14 の成分ヒストグラム・極大証人・最大配置リスト
- path: research/experiments/g-reconfiguration-census-20261209/output/n7-g9-bridge.json
  role: certificate
  note: G_9ブリッジ解析結果（主成分81,243,352・孤立極大9石1,295,820・合併数4,745,716）
- path: research/experiments/g-reconfiguration-census-20261209/scripts/g10.js
  role: verifier
  note: 列挙・解析スクリプト（BAD表照合モード付き）
- path: research/experiments/g-reconfiguration-census-20261209/scripts/g9bridge.js
  role: verifier
  note: G_9ブリッジ解析スクリプト
---

# 7×7のG_9/G_10リコンフィギュレーショングラフの全成分センサス

安全配置（石数≥t）を頂点、安全性を保つ1石の追加・削除を辺とする変形グラフ G_t について、
7×7で G_9 から G_14 まで、6×6で G_7 から G_11 までの成分構造を完全列挙で決定した（2026-12-09、
K0282残件）。座標・定義は出典実験READMEとDISCOVERY_CORNER_GATE_AND_COMPONENTS.mdに従う。

## 主結果（7×7、有限計算）

1. **G_9**: 頂点 82,539,172（9石 55,173,324 + size≥10 27,365,848）。成分 1,295,821 =
   単一主成分 81,243,352（**size≥10の安全配置はすべて主成分**）+ 孤立極大9石 1,295,820。
   ブリッジ合併数 4,745,716 = G_10成分数 − 1（全非主成分が9石経由で主成分に合流）。
2. **G_10**: 頂点 27,365,848。成分 4,745,717 = 主成分 22,615,424（16最大配置を含み、
   size≥12は全て主成分）+ 孤立極大10石 4,745,296 + 12頂点スター412個（極大11石+その11個の
   10石部分集合）+ 23頂点ダブルスター8個（2個の極大11石が10石を1個共有）。
   主成分外の11石はちょうど428個で全て極大（安全な追加なし）。
3. **G_12〜G_14**: G_12 成分 153,576（最大配置成分8×903の外に孤立極大12石152,776 +
   多頂点成分4,792）、G_13 成分 1,968 = 15頂点成分16個（最大配置+14個の13石部分集合）+
   孤立極大13石 1,952、G_14 = 16孤立。
4. **size≥9の極大配置個数**: 9石 1,295,820 / 10石 4,745,296 / 11石 2,131,684 /
   12石 152,776 / 13石 1,952 / 14石 16。全 G_k で孤立頂点数 = 極大k石配置数が一致。
5. **正確な安全部分集合計数**: c(9)=55,173,324, c(10)=23,478,868, c(11)=3,707,028,
   c(12)=177,760, c(13)=2,176, c(14)=16（c(10..14)は2独立ランで一致）。

## 6×6（有限計算）

G_7: 成分 3,953 = 主成分 3,713,368（size≥8は全て主成分）+ 孤立極大7石 3,952。
G_8: 頂点 1,934,024、最大成分 1,818,528（464最大配置同一成分、主成分外size≥9は0）。
G_9/G_10/G_11 は batch-07 の独立計算値と bit-exact（474,732/272,364、248成分/117、464孤立）。
size≥7極大個数: 7石 3,952 / 8石 115,496 / 9石 199,184 / 10石 30,492 / 11石 464。

## 再検証（bit-exact一致）

- K0282 の2026-10-17 G_11数値（3,886,980 / 2,136,309 / 12石5,816 / 16最大配置単一成分）:
  未再検証だった主張を独立実装で再現。
- G_12: 8成分×903（12石817+13石84+14石2）は出典ドキュメントと一致。
- 16最大配置 = 中心あり8 + 中心なし8（既知A型/B型と一致）。
- BAD表（共円・共線判定）は独立Leibniz 4×4行列式と全 C(49,4)=211,876 組で一致。

## 比較観察

「全size≥k+1が単一成分に入る」最小のkは、n=6では K_6−4 = 7（G_7で size≥8 が全て主成分）、
n=7では K_7−5 = 9（G_10には428個の極大11石スターが残る）。この閾値のn依存性は
観察であり、一般則としては未定。

## エピステミックな限界

- n=6,7の有限計算であり、一般nへの全称主張ではない。
- 極大個数は size≥9（n=7）/ size≥7（n=6）が範囲。s_7=7（最小極大サイズ）より7×7には
  極大7・8石が存在し、本項目では数えていない。
- n=7のG_8は未計算（RAM制約）。11×11はUNKNOWNのまま、verdicts不消費、
  check.py/build.py未実行（repo checkoutなし・慣例開示）。