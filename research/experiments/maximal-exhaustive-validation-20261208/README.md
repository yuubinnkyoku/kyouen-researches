# K石極大安全配置 全列挙ソルバの不変条件検証と既知有限結果との整合 (2026-12-08)

## 目的

`s_11` の未確定帯 `8 ≤ s_11 ≤ 10` (K0312) を狭めるには 11×11 における8石・9石極大安全配置の全域排除が必要である。本実験は、そのための Node.js 全列挙ソルバを不変条件テストで検証し、既知の有限計算結果（K0030 の 3×3〜6×6 分布、K0031 の s_7=7、K0032 の s_8=8、K0034 の s_10=10）と突き合わせる。あわせて 11×11 K=8 排除の本ソルバクラスでの実行可能性を測定する。

## 構成

- `scripts/catalog.js` — N×N 標準q=4盤のリッチ曲線カタログ生成（円+直線、`k(x²+y²)+Dx+Ey+F=0` の整数正規化、三つ組から一意化、≥4点を保持）
- `scripts/search2.js` — K石極大安全配置の全列挙。枝刈り: D4 prefix-canonicity、安全性（禁止点）、F-bound（`F(S)=Σ_{|C∩S|=3}(|C|−3) ≥ N²−K`）、需要境界（`F_final ≥ F_cur + U_now − r`）、被覆伝播（liveness、thr=3−r）、幅制約（両座標幅 ≤ N−2 の葉を刈る。s_{N−1} 依存）
- `scripts/search2dbg.js` — 全ノードで Unow/Fcur/G/H/forbidden/h/liveh を総当たり再計算して突き合わせる検証ビルド
- `scripts/verify_catalog.py` — カタログの独立検証（Fraction による外心+半径²、点対からの直線。JS と異なる正規化・異なる生成経路）
- `scripts/brute6.js` — 枝刈りなし総当たり列挙（小盤の真値）
- `scripts/orbit_sum.py` — WITNESS行のD4軌道サイズ集計・総配置数復元（対称軌道はサイズ<8）
- `output/` — 完了結果（`maximal_n{N}_k{K}.json`: 軌道数・軌道サイズ分布・総配置数・実行統計、`summary_matrix.json`、`verify_n11.log`: 11×11カタログ独立検証ログ）
- `reports/` — 結果報告

## 実行方法

```sh
node catalog.js 11 output/catalog_n11.json
node search2.js 11 8 constr output/catalog_n11.json 3600   # 幅制約ON
node search2.js 6 6 noconstr output/catalog_n6.json 60     # 幅制約OFF
node search2dbg.js 6 6 noconstr output/catalog_n6.json 240 # 不変条件検証
python3 verify_catalog.py 11 output/catalog_n11.json
node brute6.js 6 6 output/catalog_n6.json
```

## 重要な注意（検証なしの全列挙は偽の非存在を返す）

修正前のソルバには4つのバグがあり、うち葉処理のバグは**全ての葉を刈り「常に0証人」を返す**。この状態で実行すると 11×11 K=8 の偽の全域排除（すなわち偽の `s_11 ≥ 9`）を主張してしまう。バグの詳細と検出方法は `reports/solver-validation-20261208.md` に記録する。全列挙による非存在主張は、不変条件ビルドでの全ノード検証と既知有限結果との一致を両方満たした場合のみ採用する。

## 成果の扱い

- 本実験の完了計算は「有限盤の全数結果」であり大盤へ外挿しない。
- 未完了の探索は未完了として記録し、非存在の根拠にしない。
