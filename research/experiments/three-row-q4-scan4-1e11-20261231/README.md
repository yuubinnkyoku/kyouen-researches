# three-row-q4-scan4-1e11-20261231

3 行 q=4 固定幅ゲーム (comp2) の **scan_4@1e11**: split 素数指数
maxf >= 4 を持つ span s <= 10^11 (mult <= 200, D-cap 401) の完全列挙。
fast lane 0950z (宣言: `research/log/2026-12-31-0950z-fast-lane-scan4-1e11-declaration.md`,
commit 095f2920、K8286 仮番号で出版予定と宣言済み)。本 kit は K8285
(scan_4@1e10) の 1 桁拡張であり、engine 改変を含む唯一のレーンである。

## 手法 (engine 改変の開示と等価性検証)

engine は出版済み `research/experiments/three-row-q4-absence-ladder-20261231/scripts/ladder_scan.js`
を **1 行だけ改変**した `scripts/ladder_scan_1e11.js`:

```
TRIAL_BOUND = 100000  ->  TRIAL_BOUND = 316300
```

pbound(4, 1e11) = (10^22 + 8)^(1/4) = 316,227.7 であるため、1e5 の素数表では
1e11 到達の候補生成が不完全になる。316,300 >= 316,228 で素数表が被覆する。
改変の等価性は 3 通りの独立証拠で検証した (`output/engine_check_1e11.txt`):

1. **selftest**: search11 dump 205 行 (104 span + 101 reject) 完全再現、
   D-cap/v2/mult17-bigint PASS。
2. **pell60 再生成**: 改変 engine で再生成した pell60 表が出版表と
   byte-identical (MATCH-60/60)。
3. **1e10 等価実行**: 改変 engine で Smax=1e10 を新規ディレクトリで再実行し、
   hits・cands とも出版済み 1e10 kit (commit 925dea50) と byte-identical。
   TRIAL_BOUND の増加は候補生成の追加を生まない (1e10 では p <= 1e5 の
   Hensel 進行が既に稠密) ことが実証される。

実行 (すべて決定論的、合計 ~5 分):

```
node ladder_scan_1e11.js cands 4 100000000000   # 2.9s, pbound=316227, 6781 split primes, 2,480,107 candidates
node ladder_scan_1e11.js run 4 100000000000 7200  # ~285s, DONE, 0 unresolved
node ladder_scan_1e11.js finish 4 100000000000   # engine gates G1-G4 ALL PASS
```

**被覆論証**: mult m の span は K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1
(K8284) 以上の split 指数を持つ。maxf >= 4 の span は split 素数 p の
p^4 | s^2+8 を持ち、p <= (10^22+8)^(1/4) = 316,227.7。候補生成は
p <= 316,227 の全 1-mod-8 素数 (6781 個) の Hensel 進行
(s = ±r mod p^4) で s <= 1e11 を稠密に列挙 (2,480,107 候補、重複除去済み、
0 unresolved)。したがって scan_4@1e11 は「maxf >= 4 かつ mult <= 200 の
span <= 1e11」について完全である (D-cap 401 は mult > 200 の除外のみ)。

S=1 側: S=1 span は s=1 と Pell member のみ (既証明、K8274/K8277)。
s <= 1e11 の Pell member は k <= 14 (s_14 = 73,996,144,912; k=15 は
4.3e11 > 1e11) で、すべて maxf = 2。よって hits の S=1 行は 0 であることが
予測され、実際 267,719 行すべて S=0 だった (gates G3neg で s=1 と
Pell k <= 14 の 14 span の不出現を明示検証)。

## 結果

1. **新 mult class 3 個** (いずれも K_min = 4 (K8284) なので両側完全、
   正確な初出):
   - **mult=60 初出 10,105,964,463** (D=120, S=0)。1e11 以下に 70 span。
     初出の因数分解: 17^4 * 97^2 * 449 * 617 * 469121。
     構成的検証 PASS (combos=120, hits=60, selfConj=0)。
   - **mult=120 初出 29,951,832,888** (D=240, S=0)。1e11 以下に 5 span。
     2^3 * 17^2 * 41^4 * 97 * 313 * 521 * 8681。combos=240, hits=120, PASS。
   - **mult=160 初出 18,638,622,897** (D=320, S=0)。1e11 以下に 15 span。
     17^4 * 41 * 73 * 113 * 1753 * 2609 * 2689。combos=320, hits=160, PASS。
   3 個とも census 1e9 (K8281)・scan_4@1e10 (K8285) に現れず、
   search6@1e13 (maxf >= 6)・scan_10@1e17 (maxf >= 10) は maxf=4 の
   これらの span を原理的に発見できない。全行を `output/analysis_4_1e11.txt` に掲載。
2. **16 個の K_min=4 open mult の不在境界を 1e10 → 1e11 に更新**:
   {25, 37, 45, 50, 62, 67, 75, 90, 100, 112, 125, 135, 150, 180, 187, 200}
   (`output/targets_4_1e11.txt`)。mult=112 は search6@1e13 の
   maxf >= 6 ヒストグラムと合わせて **FO(112) ∈ (1e11, 1e13]** に更新。
   残り 15 mult は FO > 1e11 (上界なし)。
3. **maxf >= 4 span の 1e11 以下の完全ヒストグラム** (267,719 行、
   `output/analysis_4_1e11.txt`、full hits は digest のみ出版、下記):
   mult 5:102105, 6:6359, 7:419, 8:26, 9:3, 10:105740, 12:6339, 14:368,
   15:411, 16:26, 18:22, 20:37092, 21:2, 24:1994, 28:108, 30:336, 32:6,
   36:22, 40:5561, 48:289, 56:15, 60:70, 72:4, 80:372, 84:1, 96:9, 120:5, 160:15。
   maxf 分布: 4:251707, 5:15037, 6:913, 7:58, **8:4**。
   maxf=8 は 17^8 leg の 4 span (mult 9 が 3 個、mult 18 が 1 個) が初達成。
4. **系 (有限だが全域): 1e11 以下のすべての span の split 指数の最大値は
   ちょうど 8**。maxf=9 は本列挙に不在、maxf >= 10 は出版済み
   scan_10@1e17 (9,480 行) に s <= 1e11 の行が 0 行 (本セッションで
   firsthand 再確認、最小行 2,176,072,747,695 = 2.2e12、
   `output/hits10_filter_1e11.txt`) であることから不在。
   1e10 での値 7 (K8285) から 8 に更新。
5. **12 個の既知 FO の交叉確認** (G8): K_min >= 4 の mult
   {5, 7, 10, 14, 15, 20, 21, 28, 30, 56, 80, 84} の初出が本走査の
   min-hit と完全一致 (84@90,831,182,509 は (1e10, 1e11] の既知値を再確認)。

## 検証 (独立経路を含む)

- **engine finish ゲート**: G1 (search11 再現)、G2 (既知初出)、
  G3 (maxf=6 負の control)、G4 (Pell member) ALL PASS
  (`output/report_4_100000000000.txt`)。
- **外部ゲート** (`scripts/gates_11.js`, `output/gates_11_output.txt`) ALL PASS:
  - G5 census 交叉: K8281 census (独立 root-sieve engine) の 29 個の
    first-occurrence span を再因数分解し、「hits に在る ⟺ maxf >= 4」が
    29/29、mult 完全一致。
  - G5b 量的検証: K_min=4 census mult {5,7,10,15,20,30} の s <= 1e9 計数が
    census multCounts {1410, 3, 1177, 8, 331, 2} と完全一致。
  - G3neg: max maxf = 8 (>= 10 なし)、Pell k <= 14 の 14 span と s=1 は
    hits に不出現。
  - **G7 (拡張の包含検証)**: 出版済み 1e10 hits (28,592 行) が本 hits に
    row-for-row で包含 (miss=0)。拡張が既知結果を保存することの全数検証。
  - G8: 12 個の既知 FO == min-hit。
  - G6: s 昇順ソート、ターゲット結果表。
- **構成的検証**: 新 3 class の初出 span について combo_verify (K8270 kit、
  不改変) PASS ×3 (`output/combo_verify_new3.txt`)。
- **等価性**: 改変 engine の selftest・pell60・1e10 再実行
  (`output/engine_check_1e11.txt`)。

## hits ファイルの取り扱い (digest 出版)

full hits `hits_4_100000000000.txt` は 13,280,969 bytes (267,719 行) で
repo の実用サイズを超えるため push していない。かわりに MANIFEST に
sha256 digest と再生成レシピを記載する。再生成は決定論的 (~5 分):

```
node scripts/ladder_scan_1e11.js cands 4 100000000000
node scripts/ladder_scan_1e11.js run 4 100000000000 7200
sha256sum hits_4_100000000000.txt   # MANIFEST の digest と一致すること
```

## 限界

- 有限計算であり、10^11 を超える範囲 (および mult > 200) には主張しない。
- 1e12 への拡張には pbound(4, 1e12) = 10^6 の素数表 (TRIAL_BOUND ~1e6) と
  候補 ~2.5e7 が必要 (概算 ~50 分)。
- mult=60/120/160 の密度・パターン解析 (70/5/15 span の構造) は今後の課題。
- 11x11 空盤の値とは独立 (本計算は 3 行固定幅の数論的構造のみ)。
  verdicts 不消費・生成領域不編集 (本セッション慣例)。

## ファイル

- `scripts/ladder_scan_1e11.js` — engine (出版 ladder_scan.js の TRIAL_BOUND のみ改変、diff 1 行)。
- `scripts/gates_11.js` — 外部ゲート (G5/G5b/G3neg/G7/G8/G6)。
- `output/report_4_100000000000.txt` — engine finish レポート (ゲート結果込み)。
- `output/analysis_4_1e11.txt` — 派生統計 (maxf 分布、maxf=8 の 4 span、
  per-mult 3 分割計数、min-hit 表、新 3 class の全行)。
- `output/targets_4_1e11.txt` — 20 ターゲットの結果表 (16 不在 + 4 FOUND)。
- `output/combo_verify_new3.txt` — 新 3 class 初出の構成的検証。
- `output/gates_11_output.txt` — 外部ゲートログ (ALL PASS)。
- `output/engine_check_1e11.txt` — 改変 engine の等価性証拠。
- `output/hits10_filter_1e11.txt` — scan_10@1e17 の s <= 1e11 firsthand 再確認。
- `output/cand_4_100000000000.meta.json` — 候補生成メタデータ。
