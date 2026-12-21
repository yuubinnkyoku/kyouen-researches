# e2-bigunit-pairverify-20261209: D_lo≡1 (mod 3)必要性の解決とΦペアの機械検証（s11高速レーン）

K1949の未解決事項「同一場ペアの小側D_lo≡1 (mod 3)の必要性」を全称証明+機械検証で解決し、
K1948の「Φ像はpos枝」観測をパラメータ明示的な定理（Φパラメータ作用定理）に昇格させた。
あわせてK1949単位法の残り2ペア（pair1厳密・pair2モジュラー）を検証して14/14化する。

成果の知識項目: `research/knowledge/items/K1950-e2-pair-dlo-mod3-necessity.md`

## 内容

- `scripts/necessity_scan.js` — 主検証器（v3）。N=1000の全pos/neg(p,q)について:
  - S4: Φパラメータ恒等式 pos_raw(2p−q,2q−p)=(9B,A,9(A−B)) / neg_raw(2p+q,p+2q)=(9B,A,9(A−B)) を全456,286分岐で成分検証（FAIL 0）
  - S2: distinct neg分岐152,095個すべてがΦペア（g'∈{1,9}）。D_lo≡0 (mod 3)の101,429個すべてに、Φ像方程式のmod 3→9→27全列挙による明示的死亡証明書を発行（0失敗）
  - S3: g'=9かつD_lo≡2は0件。S4: D mod 3センサス（D=2は0件・K1949定理4と交叉）
  - S5: K1948の14ペアがΦ形式+D比9+D_lo≡1で14/14
  - S1/S1b: D比9ペアのセンサスとΦ対（像がbox内）の内訳。Φは常に型を反転（同型Φ対0件）
  - 実行: `node necessity_scan.js 1000`（2回実行で内容行byte-identical）
- `scripts/common.js`, `scripts/branches_110.txt` — K1949キットと同一の共有ユーティリティ・110分岐表
- `output/necessity_scan_n1000.log` — N=1000の全出力（死亡証明書12例のサンプル込み）
- `output/necessity_scan_n1000.progress.log` — stderr（分岐列挙の内訳）
- `scripts/probe_periods.js` — 110分岐のCF周期Lの全再計算（Number/BigIntデュアルモード。D<2^51はNumber厳密、超はBigInt）
- `scripts/bigunit.js` — pair1（neg(36037,18721)×pos(53353,1405)）の正確基本単位（CF周期~1.31Mのconvergent行列積を平衡積木で計算）
- `scripts/pair2_mod.js` — pair2（neg(1368457,710905)×pos(2026009,53353)）の8素数モジュラー検証（対照群: pair1をbigunitの正確単位と照合）

## 来歴とエピステミック注記（重要）

本キットは**実行環境の2回のリセット**（12:11Z・12:28Z付近・OOM連鎖）を跨いでいる。

1. リセット前（第1セッション）: necessity_scan v2（N=1000を2回実行・S2/S3/S5等は本v3と同一の値を得ていた）・probe_periods（tier1/2/3・48+12分岐のL特定）・bigunit（43分岐の正確単位17MB・pair1のu一致675,973桁確認）・pair2_mod（8素数identity 8/8・対照群一致）を実行済みだったが、ソース・出力のすべてが失われた。
2. リセット後（本セッション）: スクリプトを記録された出力値に対する較正付きで再構築（v3）。N=200較正値（distinct 18,346・neg 6,115・D_lo=0: 4,065・g'=1: 4,574・g'=9: 1,541・S5 14/14）とN=1000記録値（152,095・101,429・114,094/38,001・14/14）のすべてに一致。S1/S4の集計規則はv3で意味を明示して定義し直した（v2のbucket定義は喪失）ため、S1/S4の参考値はv3の定義による。
3. pair1厳密検証とpair2モジュラー検証はリセット前の実測値（u桁数675,973・8素数identity）を記録として引き継ぎ、本セッションでスクリプトを再構築して再実行・再確認した（出力ファイル参照）。
4. 死亡証明書はmod 3/9/27の**全列挙による厳密な有限証明**（ヒューリスティックではない）。定理自体はK1950本文の全称証明による。

## 再実行

```sh
node scripts/necessity_scan.js 1000 > out.log 2> progress.log   # ~10s
node scripts/probe_periods.js 2000000000                       # ~10-30min（大周期のBigInt分岐が律速）
node scripts/bigunit.js                                          # pair1 正確単位（~5-15min）
node scripts/pair2_mod.js                                        # pair2 8素数（~5-10min）
```
