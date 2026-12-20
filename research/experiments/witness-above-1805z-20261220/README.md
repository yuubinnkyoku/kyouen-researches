# WITNESS-ABOVE kit (witness-above-1805z-20261220)

K2741 (WITNESS-ABOVE) の検証キット。主張: すべての k≥3・両窓 (ep−, ep+)・全簡約有理 spot θ において、
窓パターンの witness 値 k 個 (2M_r = 2N^k(|cos 2rθ|+|sin 2rθ|)) はすべて box_q0 より真に大きい (never-below)。
ep+ 側は 2 行証明、ep− 側は g(w)+g(kw) の 4 区間分解 (I1/I2/I3/I4+内点) による手証明。
K2736 本文「witness 値は below になり得る」への corrigendum を含む (実際は常に above)。

## ファイル

- `PROOF.md` — 定理・証明・系・argmin 議論・K2736 corrigendum・エピステミック状態。
- `witabove.js` — 検証器 (3 モード: sweep / grid / proofcheck)。Node 22 で動作、依存なし。
- `singleprobe.js` — K2735 kit と verbatim (変更なし)。k=22 の 2 spot (294/11, 449/17) で
  全 C(90,5) 列挙による達成単原子形式の独立確認に使用。
- `model.js` — K2735 kit と verbatim。singleprobe.js が import する共有モデル。
- `outputs/witabove-results.json` — witabove.js 3 モードの全出力 (決定性 2 回実行で byte 一致、
  sha256 970b372f…)。
- `outputs/singleatom-achieved-2spots.json` — singleprobe 全列挙結果 (2 spot・達成単原子形式
  22 個が K2736 系1 の閉形式と完全一致)。
- `MANIFEST-sha256.txt` — 上記全ファイルの sha256。

## 実行方法

```bash
node witabove.js            # 3 モード全部 (sweep+grid+proofcheck)
node singleprobe.js         # k=22 の 2 spot 全列挙 (数分)
```

## 結果サマリ

- sweep: k=3..25 両窓、B≤20 全簡約有理 spot 1,885 spot・26,294 BigInt 検査・違反 0。
  最小相対マージン 0.222% (k=25 ep− 611/20, r=24)。
- grid: k=3..60・4001 点・違反 0。最小相対マージン 7.10e-4 (k=60)。
- proofcheck: I1/I2/I3/I4/内点/G 凹性/ψ 単調性すべて true。
- singleprobe: 294/11 (ep−) で 11 形式・449/17 (ep+) で 11 形式、すべて K2736 系1 閉形式と一致。

## 開示

- sweep は窓端 (開区間の境界) のみ 1e-9 相対マージン未満の spot を skip する
  (境界はそもそも spot として許容されないため)。
- singleprobe.js・model.js は K2735 kit から verbatim 同梱 (再現性確保のため)。
  両ファイルの内容責任は K2735 側にある。
- repo checkout がないため check.py/build.py による frontmatter 検証は未実施 (慣例開示)。
