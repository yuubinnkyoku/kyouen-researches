---
id: K2063
title: "9/1族第6世代 f10 = (2767633595, 4023563079, 4971752607, 5766072157) をPell漸化式から厳密確定（初出盤長 m10 = 5,766,072,158・予測~5.77e9と一致）。19型オフセット代数はf10込みで全成立し、C8(m) の下界は 2[m−5766072157]_+ を獲得"
kind: proposition
status: proved
topics: [geometry, rectangles, variants]
aliases:
- "9/1 family member 6 exists exactly at max chord 5766072157"
- "f10 template verified via Pell M^2-10L^2=1"
- "19-type offset algebra holds including f10"
- "C8(m) gains the lower-bound term 2[m-5766072157]_+"
relations:
- type: extends
  target: K2058
  note: census 1.52e8 が残した「次の既知候補 ~5.77e9」をPell代数で厳密に確定し、既知カタログを19型に拡張
- type: depends_on
  target: K0317
  note: foliation 正規形（A/B=9/1, g=3: 3B/g=1, A/g=3, テンプレート (9L−M, 3M−L, 3M+L, 9L+M)、族方程式 M²−10L²=1）を使用
- type: supports
  target: K2053
  note: regime 10 の条件付き定数（カタログ完全性は仮定・未証明・本文参照）
- type: related
  target: K2055
  note: f10 込み19型カタログでの depth-5 探索は未実行（m ~ 5.77e9 域の IE 深さ判定は次課題）。本項の2共有構造検証はその前提整理を供給
artifacts:
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/f10_member6.py
  role: verifier
  note: f10 のPell計算・円方程式・族方程式・盤長の全厳密検証
- path: research/experiments/four-row-q8-census-152m-20261210/output/f10_member6.txt
  role: data
  note: F1..F5 検証出力
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/offset_algebra_19.py
  role: verifier
  note: 19型（17 census + f10鏡像込み）ペア構造の Q1/Q2/L3/S16/U 全検証
- path: research/experiments/four-row-q8-census-152m-20261210/output/offset_algebra_19.json
  role: data
  note: 19型 171対の全チェック結果（ALL CHECKS PASS）
---

# 9/1族第6世代 f10 をPell漸化式から厳密確定

## 主結果（無条件）

9/1 傾き（A/B = 9/1, g = 3）のPell族は M² − 10L² = 1 の解 (M,L) でパラメータ化され、
テンプレートは (9L−M, 3M−L, 3M+L, 9L+M)。第6世代

- **f10 = (2767633595, 4023563079, 4971752607, 5766072157)**、(M,L) = (1499219281, 474094764)

は両チャード方程式 a²−2b²+c² = −8・b²−2c²+d² = −8 を厳密に満たす（`f10_member6.py`
F1..F4 全PASS・整数演算のみ）。したがって **f10 は有効な4行8点円テンプレートである
（存在は無条件・census に依存しない）**。K2058 が「次の既知候補 ~5.77e9」と予測した
最大チャードは正確には **d = 5,766,072,157**、初出盤長 **m10 = 5,766,072,158**。
第1〜5世代が census テンプレート f2/f3/f4/f7/f9 と一致することも同一スクリプトで再検証済み。

系（無条件の下界拡張）: f10 とその鏡像はそれぞれ m − 5,766,072,157 個の配置を持つので、

```
C8(m) >= [K2058 の17型閉形式] + 2*[m − 5766072157]_+      (m >= 5766072158)
```

（17型閉形式自体は B=1.52e8 census に条件付きだが、本項の加算項は f10 の存在証明のみに依存）。

## 19型オフセット代数（機械検証・ALL CHECKS PASS）

既知19型（17 census 型 + f10タプル/鏡像）全171対について `offset_algebra_19.py`
（K2058 キットの offset_algebra_17.py の直接拡張）を実行し、Q1（同行弦一致なし）・
Q2（2共有は local×local と族内 tuple×鏡像のみ）・L3（族ごとの2共有 |d| 集合は三角なし）・
S16（1共有計数 16/8/0）・U（2共有 u-vector は (3,4,4,3)/(4,3,3,4) のみ）が
**すべて成立**。f10 族内の2共有中心オフセットは {L, M, 3M, 9L} =
{474094764, 1499219281, 4497657843, 4266852876} で、f9 の {L₅, M₅, 3M₅, 9L₅} 構造
（K2058 の K(m) f9 項 {12484830, 39480499, 112363470, 118441497} と同型）そのもの。

条件付き帰結（**カタログ完全性は仮定であり未証明**）: もし m ≤ 5,766,072,157 に
新規 slope が存在しないなら、K(m) は f10 項

```
2*[max(0,m-6240166921) + max(0,m-7265291438) + max(0,m-10032925033) + max(0,m-10263730000)]
```

を獲得し、K2053 の regime 機構は k=10 に拡張される: C₁₀ = 10⁴·74/19 ≈ 38947.4、
c₁₀ = 144 + 1444/37 ≈ 183.03。この仮定は census 1.52e8 を大きく超える範囲の
完全性を要求するため、**予想として明示的に区別して記録する**（本項のstatusは
上記無条件部のみを指す）。

## エピステミック状態

- f10 の存在・値・円方程式・族方程式・m10: 無条件の数学的事実（整数演算による機械検証）。
- 19型オフセット代数: 有限全列挙の機械検証（無条件に19型について真）。
- C8 下界の加算項: 無条件（f10 の存在と配置計数のみに依存）。
- K(m) f10 項・regime 10 定数: 条件付き予想（m ≤ 5.77e9 の新規 slope 不存在は未証明）。
- 9/1 第7世代は (M,L) = (56930852179, 18003116202)・最大チャード ~2.19e11（再帰で即座に得られる）。
