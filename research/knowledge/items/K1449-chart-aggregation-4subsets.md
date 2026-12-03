---
id: K1449
title: "チャート別4点部分集合u-ヒストグラムの集計: conic-secant {3,5,6}内訳の閉形式 [PROVEN・h奇偶両方+ケース別]、tangent {3,6}組み立て、external N3 [PROVEN]・N5/N6はq≤128全列挙データ [FINITE]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称] conic-secant チャート集計。h 奇数: N3=0、N5=q(q−1)(q−2)/8、N6=q(q−1)(q−2)(q−6)/24。h 偶数: N3=(q−1)/3 (K1443 定理S 再導出)、N5=(q−1)(q−4)(q+2)/8、N6=(q−1)(q³−8q²+12q+16)/24。"
- "[PROVEN・全称] secant ケース別 N5 ((i)4有限/(ii)INF+3有限/(iii)N+3有限/(iv)INF+N+2有限): N5_(i)=(q−2)(q−4)(q−5)/8、N5_(ii)=(q−2)(q−4)/2、N5_(iii)=(q−2)(q−4)/2−3·(q−4)/3 [h偶]/(q−2)(q−4)/2 [h奇]、N5_(iv)=(q−2)/2−e+(q−2)−2e (e=1[h偶]/0[h奇])。"
- "[組み立て・PROVEN] tangent: N3=q(q−1)(q−2)/24 (K1443 定理T)、N6=C(q,4)−N3。external: N3=(q+1)/3 [h奇]/0 [h偶] (K1442 再照合)。u=4 は 3 チャート全 q で 0 個。"
- "[導出法] K1443 補題S0 の A-座標方向公式 + K1444 §2 場合分け補題 (どの 2 式も残りか矛盾) の上に、Frobenius 全単射 (x²=p の解が常にちょうど 1 つ) による A 値積の対ごとの計数 n(p)=(q−2)/2 を積み上げ。"
- "[K1450 で閉鎖] external N5/N6 の閉形式は K1450 で同定 (h 奇数 N5=(q+1)(q−2)(q+4)/8、h 偶数 N5=q(q+1)(q+2)/8、N6=q(q+1)(q+2)(q−4)/24+2N3)。本項の q≤128 (2,4,8,16,32,64,128) 全列挙データ 7 点と厳密一致。観察 27·(1,15,231) は N5/((q+1)/3)=3(q−2)(q+4)/8 の因数分解と判明 (K1450)。"
relations:
- type: refines
  target: K1444
  note: K1444 残務「secant/external の u-ヒストグラム {5,6} 内訳閉形式」の secant 側を閉形式化・PROVEN で閉鎖。external 側はデータ記録のみ (残務)。K1444 のチャート集計セル全てに閉形式を供給。
- type: related
  target: K1443
  note: 補題S0 の方向公式・定理S/T を導出の基礎として使用。h 偶数 N3=(q−1)/3 は定理S の機械再確認。
- type: related
  target: K1442
  note: external 平行四辺形計数 (q+1)/3 [h奇]/0 [h偶] を N3 として再照合。
- type: related
  target: K1447
  note: u=4 の 3 チャート不在 (定理F2) と整合する集計 (全 q で N4=0)。
- type: related
  target: K1450
  note: external N5/N6 の閉形式を K1450 が同定 (本項データと厳密一致・観察解明)。secant/tangent 集計の R 恒等式 (N5+3N3=q(q−1)(q−2)/8) は K1450 補題U' で場合分解と独立に全称証明。
artifacts:
- path: research/experiments/ag2q-chart-aggregation-4subsets-20261130/PROOF.md
  role: proof
  note: 閉形式導出全文 (secant h 奇偶・ケース別、tangent 組み立て、external FINITE データ、開発バグ 2 件の開示)
- path: research/experiments/ag2q-chart-aggregation-4subsets-20261130/probe_chartagg.py
  role: verification
  note: 決定的 probe。q=2..128 完全列挙、C1–C5 41 checks PASS、2 走 byte 同一
- path: research/log/2026-11-30-k1449-chart-aggregation-secant-declaration.md
  role: declaration
  note: 事前登録表 (publish-then-execute、事前実行の開示形式)
- path: research/log/2026-11-30-k1449-chart-aggregation-secant-completion.md
  role: completion
  note: 偏差ゼロ・全チェック PASS・K1444 残務状態更新
scope: secant/tangent の集計閉形式は正規形 hyperoval のチャートに限る全称主張 (LS・monomial への拡張は残務)。external N5/N6 は本項出版時点では q≤128 の有限データだったが、K1450 で閉形式化・全称証明済み。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
---
