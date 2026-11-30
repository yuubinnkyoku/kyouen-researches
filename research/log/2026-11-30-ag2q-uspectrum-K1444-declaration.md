# 宣言: K1444 — hyperovalチャート4点部分集合の決定方向数スペクトル（高速レーン）

日付: 2026-11-30 / レーン: 高速レーン（AG(2,q) 基礎理論・共円一般化）
repo HEAD（出版開始時点）: f8dfbb89c4bc3938f1caaa5c030cd91ebde95211

## 目的

K1443（tangent/secant チャート平行四辺形分類）の証明体系から派生した
「4 点部分集合の決定方向数 u に u=4 が構造的に現れない」という現象を
定理化し、K1443 完了ログの有限実測（secant h 奇数 minDet=5）を
全称証明に昇格させる。

## 事前登録表（出版後に検証する主張）

| 主張 | ステータス（予定） | 手法 |
|---|---|---|
| 定理 A: tangent chart で u ∈ {3,6} | PROVEN・全称 | K1443 補題 T1（u 和で方向単射）+ char 2 同値性 |
| 定理 B: conic-secant chart で u ∈ {3,5,6}（u=4 不在） | PROVEN・全称 | K1443 方向公式 D1–D4 による 4 ケース場合分け、どの 2 つの matching 方程式も残りか矛盾 |
| 定理 C: max_u(4) = tangent q−2（全 h）/ secant q−2（h 偶数）/ secant q−4（h 奇数 q≥8） | PROVEN・全称 | 定理 A/B + u=5 存在の A 値構成（counting q≥8） |
| 補題 L: external 方向ラベル λ(s,t)=(st+c)/(s+t+1), λ(s,N)=s²+c, λ(s,INF)=s, λ(INF,N)=∞ | PROVEN・全称 | 直線公式の直接計算 + 全ペア機械照合 q≤256 |
| 観察 D: external chart でも u=4 不在 | EXHAUSTIVE（全 chart q≤16、3 chart q=32,64）+ CONJECTURE | 決定的全列挙 |
| 観察 D 派生: external h 奇数 max_u(4)=q−2 | PROVEN | K1442 型 A/B 平行四辺形の存在 |
| 機械パターン: secant h 奇数 u=5 witness {P(2),P(3),P(4),P(5)}（q≤2048）、external h 偶数 witness {P(0),P(1),P(2),P(3)}（q≤2048） | 有限観察 | 構造化探索 |

## 事前実行の開示

kit（probe_k1444.js・verify_k1444.py・PROOF.md・README.md・MANIFEST.md・
fresh_run.sh・out/*.json）は本宣言の前にローカルで作成・実行済み
（publish-then-execute 方式: 上記の主張は宣言時点で確定している）。
宣言の役割は、検証プロトコルとスコープの事前固定:

- probe: 決定的（SEED 73006 記録・未使用）、2 走 byte 同一。
- verifier: 独立実装（桁ごと多項式環 GF、行簡約交点計算、別 brute、
  probe 出力 cell-by-cell 突合、witness 独立再検証）。ALL_OK・2 走 byte 同一。
- fresh_run.sh: クリーン再実行で probe 12 checks・verifier ALL_OK・
  FRESH-RUN OK を確認済み（約2分）。

## 過大主張の回避

- 観察 D の external u=4 不在は有限（q≤64）+ CONJECTURE と明示する。
  退化 polar B((x,y,z),(x',y',z'))=xz'+zx' での証明尝试が
  成功しなかった経緯（対角三角形の self-polar 性が char 2 で一般に
  成り立たない具体例、N 含有集合への退化 quadrangle 極限論法の破綻）を
  PROOF.md に開示する。
- u-ヒストグラム {5,6} 内訳の閉形式は主張しない（データとして記録）。
- 標準 11×11 空盤・19 roots・二石 root・全 closure class の verdict は
  全時点 UNKNOWN・本項で不消費。

## 予定する出版構成

1. 本宣言（research/log/2026-11-30-ag2q-uspectrum-K1444-declaration.md）。
2. kit: research/experiments/ag2q-uspectrum-4subsets-20261130/（8 ファイル）。
3. 完了ログ + knowledge item K1444-uspectrum-4subsets.md
   （relations: K1441, K1442, K1443）。

## ハッシュ（kit、宣言時点）

```
6a7aae2ed9b804f999108f1ba5449c19040c63c4c6593e58cfb9f1b8af1b0050  probe_k1444.js
78c378db91ca84ab4c76fafca6f0f9249886047646359f9fefae432ba6c1b26e  verify_k1444.py
5f8126b2bada8d902314c91931acd070ba24316bf8d3e74a76cb7a0d21f36212  PROOF.md
4ed9001c08c0fe738852b1c4b96dd0663be30995154c6daf1304ae968fbfa349  README.md
1e05f5703f9e5c6f46aa7b4a1c43690410bc0ccff053d87f95cd9c40eff92399  fresh_run.sh
86aaada3b40e0d2f753113cf6d7eda09c4be5493a2f3801983d221538c34713c  out/probe_k1444.json
4eb2bd538f76cc510b50d9523fd32a3134fa64396bda99a38dab47f2bb8d65c7  out/verify_k1444.json
```
