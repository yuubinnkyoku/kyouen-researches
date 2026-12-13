# parabola-zerosum-20261212 — 放物線盤（零和4点ゲーム）

放物線 y=x² 上の整数点 (t, t²), t∈[−n, n] を盤とする共円ゲーム。
4点が共円 ⟺ t₁+t₂+t₃+t₄=0（円と放物線の交点の四次方程式に x³ 項が無いため）、
共線の4点は存在しない。よって本ゲームは **零和4部分集合ゲーム** と完全に対応する。

## 結果（n=3..12 全局面 Grundy、n=14,16 は容量まで）

- 最大安全サイズ **K(n) = n+2** が全範囲（n=3..16）で一致（n=14,16 は分枝限定で最適証明）。
- 最小極大サイズ s(n) = 4,5,5,5,6,6,6,6,6,7,7,7（n=3..16、緩やかに増加）。
- 勝者：先手・先手・後手・後手・先手・先手・先手・後手・後手・先手（n=3..12）、
  空盤 Grundy は最大で 4（n=9）。

## ファイル

- `geom.py` — 零和判定（主）と一般化円行列式（独立）の二重実装
- `run_all.py` — 安全集合エンジン（`../eisenstein-hexpatch-20261212/engine.py` を import）
  による決定的ドライバ
- `test_geom.py` — 2 テスト（n≤6 全四点組で2判定一致、手計算ケース）
- `output/results.json` — 全結果

## 再現

```
python test_geom.py
python run_all.py
```

```
sha256  783214d5ac7a2ad2e4f5775d2c8bf9a0dbb569848037129f2b2cec62a5ee4a08  output/results.json
sha256  260c1961c376fd5adfaf783050683eab0adaba00f5e2cb029d54f42b8ff88dbc  output/extension.json
sha256  1370617982cf336002eb1c7f6e1e3e1038a62a05b4f015070b1a242ac19e675a  output/go_search.json
sha256  3691228834afb9c35e2208cb3059cbbf227e3bdbf56983244359c1f575652723  output/go_search2.json
sha256  c587a6b0fae3ee69415096548be451cde7823a26069782a7565c7041ca483f08  output/minimal32.json
sha256  9d4e27f2d83956b34c3824dbc06af058146427a97b800fcda1dff456c75fb452  output/minimal33.json
sha256  a6e2c66d72851315d8c13c4447cb1a1dc99fd301a7e5f2f7520f958ae5dd3088  output/rsa.json
```

## Go 完全探索（s の確定）

- `solver/satsearch.go` — 飽和集合探索の Go 実装（Python と同じ剪定規則）
- `go_search.py` — インスタンス生成＋Go 実行＋証人の独立検証を行い
  `output/go_search.json` を生成するドライバ（Go ツールチェインが必要）
- 結果：s(15)=7、s(19)=s(20)=s(21)=s(22)=8（いずれも完全探索で確定）
