# q0struct (ep− q0-subset 構造分解) — q0count(ep−) = 4·C(s/2,3)+2 の構造説明 [COMPUTED]

fast lane s11, 2026-12-20 0830z task 4。K2709/K2710 で発見された
q0count(ep−) = 4·C(s/2,3)+2 則 (6 点) の**構造説明**。
q0-subset (box = box_q0 = +g2+g_{2K} を与える 5 点部分集合) を
k=6..10 (s=10..18) の各窓内有理 spot で全列挙し、index 構造を分類した。

## 発見した構造 (窓内 11 spot すべてで剛・index タプルは spot 間で完全同一)

点配置: P± = (0, ±R0) (極 2 点)、rung r の 4 点
(±x_r, ±H_r)。q0-subset は次の 3 族に**完全分解**される:

1. **両極を含む subset は存在しない** (poleBoth = 0)。
2. **P± 族** (各極 2·C(K−2,2)+1 個): 極 + rung-1 の H 符号対応ペア
   {(x1,±H1), (−x1,±H1)} + 以下のいずれか:
   - 中間 1 点 (rung a ∈ 2..K−2、極と逆 H 側) + rung-K の 1 点
     (x 符号一致): 2(K−3) 個
   - rung-K の両点 (逆 H 側): 1 個
   - 中間 2 点 (rungs a<b、x 符号そろって極と逆 H 側) + rung-K の 1 点
     (x 符号一致): 2·C(K−3,2) 個
   計 2(K−3) + 1 + 2·C(K−3,2) = **2·C(K−2,2)+1**。
3. **無極族** (4·C(K−2,3) 個): rung multiset は
   {1,1,a,b,K} (a<b ∈ 2..K−2) または {1,a,b,c,K} (a<b<c ∈ 2..K−2)。
   各 group は**ちょうど 4 個** = (rung-1 をペアで取るか 1 点で取るか) ×
   (H 向き 2) × (x 符号 2) の剛な符号パターン。
   group 数 = C(K−3,2) + C(K−3,3) = C(K−2,3)。

## 計数恒等式 (Pascal 2 段)

```
q0count(ep−) = 2·(2·C(K−2,2)+1) + 4·C(K−2,3)
             = 4·C(K−2,2) + 4·C(K−2,3) + 2
             = 4·(C(K−2,2)+C(K−2,3)) + 2
             = 4·C(K−1,3) + 2            (Pascal)
             = 4·C(s/2,3) + 2             (s = 2K−2)
```

K=6..10 で 42/82/142/226/338 を再導出 (K2709/K2710 の観測値と完全一致)。
**則の「4·C(s/2,3)」の 4 は各 group の符号パターン数、「+2」は
両極の type-C (rung-1 ペア + rung-K 両点) の 2 個**に対応する。

## 予想 (q0-STRUCT、全称・未証明)

この 3 族分解は全偶数 s ≥ 10 の ep− 窓で成立する:
(i) 各族の member の box は窓内で恒等的に g2+g_{2K}
(単調性機構で証明可能な見込み・K2711 の T1–T7 手法と同型)、
(ii) 他の 5-subset は box = g2+g_{2K} を取らない。
(i)+(ii) が証明できれば q0count(ep−) = 4·C(s/2,3)+2 は全称定理になる。
q0count(ep+) = 2 の構造説明 (どの 2 subset か) は次の課題。

## 窓外の観測 (副次的)

- 窓の下側 (t < cot(π/(2s))) では構造は**切断**される
  (K=10, t=11 で 338→224、type F group と poleOne type A/B/C が欠落)。
- K=8, t=9.25 (窓上端 9.1948 の直上) では**全構造が存続** (142)。
  構造の上側境界は窓上端より上にある。

## 実行方法

```sh
node q0struct.js    # 5 k × 1 spot の初回構造分解 (q0struct1.json)
node q0struct2.js   # 5 k × 3 spot の分解検証 + 符号シグネチャ (q0struct2.json)
node xcheck-struct.js  # 独立実装 (再帰組合 + box5) による K=10 spot 23/2 の再計算
```

## 検証

- xcheck-struct.js (独立実装・再帰組合列挙 + model.js box5):
  K=10 spot 23/2 で total 338・poleOne 114・poleNone 224・per pole 57・
  group 56・全 group size 4・poleOne の index タプル完全一致・allOK true。
- 決定性: q0struct2.js 2 回実行 byte 一致 (sha256 9cacca3b…)。
- 窓内 11 spot (K=6: 13/2, 19/3・K=7: 23/3, 31/4・K=8: 9/1, 64/7・
  K=9: 41/4, 31/3, 123/12・K=10: 23/2, 173/15) で全検証項目 OK。

## ファイル

- `q0struct.js` (初回分解)、`q0struct2.js` (多 spot 検証 + シグネチャ)、
  `xcheck-struct.js` (独立交叉検証)、`model.js` (s12〜s18 kit と同一 sha256)
- `outputs/q0struct1.json`、`outputs/q0struct2.json`、
  `outputs/xcheck-struct.json`、`outputs/determinism.txt`
- `MANIFEST-sha256.txt`

## エピステミック状態

[COMPUTED] (k=6..10 の有限 spot・完全列挙)。q0-STRUCT 予想は
[CONJECTURED] (全称・未証明)。k-ladder 則 4·C(s/2,3)+2 は本項の
構造分解により [OBSERVED-EXPLAINED] (計数は構造の帰結として導出)。
11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
