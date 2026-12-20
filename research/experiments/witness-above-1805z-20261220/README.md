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
- `ooscheck.js` — K2741 out-of-sample 検証器。出版 prescan データ (s12..s50 kits)
  の全 spot で (a) 窓パターン形式が belowForms に現れないこと (never-below・本命)、
  (b) singleAtomAchieved 計数と singleIdents サンプルが K2736 パターンと整合することを検査。
  k はファイルの k フィールドから読む (kit 名と k の対応は世代で一貫しないため)。
- `pincheck.js` — 出版 belowForms データが真の box_q0 pin (K2685 QG: ep− = +g2+g_{2k},
  ep+ = +f_{2k}+g_{2k}) と BigInt で整合することを検査。prescan30/32 の boxq0 ラベル
  異常が値レベルではなくラベルのみであることの診断にも使用。
- `runbattery.js` — 上記 2 検証器を全 18 prescan ファイルで走らせるドライバ。
- `outputs/witabove-results.json` — witabove.js 3 モードの全出力 (決定性 2 回実行で byte 一致、
  sha256 970b372f…)。
- `outputs/singleatom-achieved-2spots.json` — singleprobe 全列挙結果 (2 spot・達成単原子形式
  22 個が K2736 系1 の閉形式と完全一致)。
- `outputs/oos-battery.json` — out-of-sample バッテリー結果 (18 ファイル・1,419 spot・
  違反 0・決定性 2 回実行 byte 一致)。
- `outputs/pincheck-battery.json` — pin 整合バッテリー結果 (18 ファイル allOK・
  prescan30/32 はラベルのみの誤りと診断)。
- `MANIFEST-sha256.txt` — 上記全ファイルの sha256。

## 実行方法

```bash
node witabove.js            # 3 モード全部 (sweep+grid+proofcheck)
node singleprobe.js         # k=22 の 2 spot 全列挙 (数分)
node runbattery.js          # out-of-sample + pincheck バッテリー
                            # (要: 出版 kit から取得した prescan*.json 18 ファイル)
```

## 結果サマリ

- sweep: k=3..25 両窓、B≤20 全簡約有理 spot 1,885 spot・26,294 BigInt 検査・違反 0。
  最小相対マージン 0.222% (k=25 ep− 611/20, r=24)。
- grid: k=3..60・4001 点・違反 0。最小相対マージン 7.10e-4 (k=60)。
- proofcheck: I1/I2/I3/I4/内点/G 凹性/ψ 単調性すべて true。
- singleprobe: 294/11 (ep−) で 11 形式・449/17 (ep+) で 11 形式、すべて K2736 系1 閉形式と一致。
- **out-of-sample バッテリー**: 出版 prescan 18 ファイル (k=7..25・k=23 を除く)・
  1,419 spot・never-below 違反 0・K2736 達成整合すべて true。全データが K2741 より前に
  他セッションが生成したもので、定理の独立確認になっている。
- **pincheck バッテリー**: 全 18 ファイルの belowForms が真の box_q0 pin と BigInt 整合。
  prescan30 (k=16)・prescan32 (k=17) の boxq0 ラベル (+g2+g30) は真の pin
  (+g2+g32 / +g2+g34) と異なるが、belowForms データ自体は真の pin と整合
  (ラベルのみの誤り・s30/s32 kit への corrigendum 注意)。

## 開示

- sweep は窓端 (開区間の境界) のみ 1e-9 相対マージン未満の spot を skip する
  (境界はそもそも spot として許容されないため)。
- singleprobe.js・model.js は K2735 kit から verbatim 同梱 (再現性確保のため)。
  両ファイルの内容責任は K2735 側にある。
- out-of-sample バッテリーの入力 prescan*.json は本 kit に同梱せず、出版済み
  s12..s50 kit の outputs から取得する (runbattery.js の sources 参照)。
  取得時のバイト数は prescan12=49,843・prescan14=134,995・prescan16=166,135・
  prescan18=198,700・prescan20=234,664・prescan22=279,659・prescan24=312,893・
  prescan26=383,862・prescan28=412,962・prescan30=470,385・prescan32=560,374・
  prescan34=634,976・prescan36=654,433・prescan38=711,023・prescan40=502,841・
  prescan42=507,497・prescan48=600,116・prescan50=697,648 (GitHub API サイズと一致確認済み)。
- 早期 kit (s12) の window レベル neverBelowAchieved リストは意味論が世代で異なり
  (k=7 ep− で per-spot データ上達成かつ never-below の +2g12 が含まれない)、
  ooscheck.js では情報扱い (ok 判定に不使用)。per-spot belowForms (完全リスト) が権威。
- repo checkout がないため check.py/build.py による frontmatter 検証は未実施 (慣例開示)。
