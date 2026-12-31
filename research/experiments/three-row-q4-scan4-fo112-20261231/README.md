# three-row-q4-scan4-fo112-20261231

3 行 q=4 固定幅ゲーム (comp2) の **scan_4@211,953,503,751**: split 素数指数
maxf >= 4 を持つ span s <= 211,953,503,751 (mult <= 200, D-cap 401) の完全列挙。
Smax は search6@1e13 が記録した mult=112 の witness (211,953,503,751) そのもので、
「FO(112) <= Smax が既知」かつ「Smax 未満で scan_4 が完全」という組み合わせで
**FO(112) を正確に確定**する。fast lane 0950z 続編 (K8288)。

## 手法 (engine 改変の開示と等価性検証)

engine は出版済み `research/experiments/three-row-q4-absence-ladder-20261231/scripts/ladder_scan.js`
を **1 行だけ改変**: `TRIAL_BOUND = 100000 -> 461000`。
pbound(4, 211953503751) = (211953503751^2 + 8)^(1/4) = 460,384 < 461,000 で
素数表が被覆する。等価性の証拠 (`output/engine_check_461k.txt`):

1. selftest (search11 dump 205 行) PASS。
2. 1e10 等価実行: TRIAL_BOUND=461000 で Smax=1e10 を再実行し、出版済み
   1e10 kit (commit 925dea50) と hits・cands とも byte-identical
   (セッション内で確認)。
3. witness 再現: factorSBig(211953503751) = mult=112, D=224, S=0,
   17^6 * 41 * 113 * 193 * 457 * 4554617 (search6@1e13 の記録と一致)。

実行 (決定論的、合計 ~15 分):
```
node ladder_scan.js cands 4 211953503751   # 8.1s, pbound=460384, 9567 split primes, 5,256,691 candidates
node ladder_scan.js run 4 211953503751 275  # 3 chunks (~275s each), DONE, 0 unresolved
node ladder_scan.js finish 4 211953503751  # engine gates G1-G4 ALL PASS
```

**被覆論証**: mult m の span は K_min(m) = min(maxprime(2m), maxprime(2m+1)) − 1
(K8284) 以上の split 指数を持つ。maxf >= 4 の span は split 素数 p の
p^4 | s^2+8 を持ち、p <= 460,384。候補生成は p <= 460,384 の全 1-mod-8 素数
(9567 個) の Hensel 進行で s <= Smax を稠密に列挙 (5,256,691 候補、
0 unresolved)。したがって「maxf >= 4 かつ mult <= 200 の span <= Smax」
について完全。S=1 側: s=1 と Pell k <= 14 (s_14 = 7.4e10; k=15 は 4.3e11
> Smax) はすべて maxf <= 2。実際 555,870 行すべて S=0。

## 結果

1. **FO(112) = 211,953,503,751 (正確な初出、両側)**。
   K_min(112) = 4 (224 = 2^5*7, 225 = 3^2*5^2) なので mult=112 の全実現は
   maxf >= 4 を持ち、本走査の完全性から Smax 未満の mult=112 span は
   存在しない (hits 中の mult=112 は witness の 1 行のみ)。
   よって FO(112) = 211,953,503,751 が確定する。K8285 の (1e10, 1e13]、
   K8286 の (1e11, 1e13] から確定値へ更新。構成的検証 PASS
   (combos=224, hits=112, selfConj=0)。
2. **FO(45) = 166,859,595,001 (正確な初出、両側、新規)**。
   K_min(45) = 4 (90 = 2*3^2*5, 91 = 7*13)。3^2 * 17^2 * 41^4 * 401^2 * 23557969、
   D=90, S=0。combos=90, hits=45, selfConj=0、構成的検証 PASS。
   K8286 の 16 不在 mult のうち 1e11 < s <= 2.1195e11 で解決。
3. **FO(90) = 202,581,598,373 (正確な初出、両側、新規)**。
   K_min(90) = 4 (180 = 2^2*3^2*5, 181 は素数)。3^2 * 17^4 * 41^2 * 73^2 * 977 * 6238121、
   D=180, S=0。combos=180, hits=90, selfConj=0、構成的検証 PASS。
4. **残り 13 mult の不在境界を 1e11 → 2.1195e11 に更新**:
   {25, 37, 50, 62, 67, 75, 100, 125, 135, 150, 180, 187, 200}
   (`output/analysis_4_112fo.txt`)。K_min=4 クラス (mult <= 200) の未確定は
   この 13 個になった。
5. **交叉確認**: FO(42) = 158,512,925,985 (K_min=6) が search6@1e13 の
   公表値と独立に一致 (本走査の min-hit = 42 の行、1 行のみ)。
   mult=64 (150,547,528,215) と mult=144 (157,845,593,195) は
   maxf >= 4 の最小ヒット (K_min < 4 なので FO ではない)。
6. **全域系の更新**: s <= 2.1195e11 のすべての span の split 指数の最大値は
   **ちょうど 8** (maxf=8 は 17^8 leg の 9 span、maxf=9 不在、maxf >= 10 は
   scan_10@1e17 の最小行 2.176e12 > Smax により不在)。
   maxf 分布: 4:522564, 5:31289, 6:1882, 7:126, 8:9。

## 検証 (独立経路を含む)

- engine finish ゲート G1–G4 ALL PASS (`output/report_4_211953503751.txt`)。
- **量的交叉 (独立手段)**: 本 hits の s <= 1e10 部分行数 28,592・per-mult
  ヒストグラムが出版済み 1e10 kit と完全一致、s <= 1e11 部分 267,719 行・
  ヒストグラムが K8286 と完全一致 (19+28 mult 全数一致、`output/engine_check_461k.txt`)。
- **構成的検証**: FO(45)/FO(90)/FO(112) の 3 span について combo_verify
  (K8270 kit、不改変) PASS (`output/combo_verify_fo3.txt`)。
- witness の再因数分解 (engine factorSBig) で mult=112 を確認。

## hits ファイルの取り扱い (digest 出版)

full hits `hits_4_211953503751.txt` は 28,309,582 bytes (555,870 行) のため
push していない。MANIFEST に sha256 digest と再生成レシピを記載する。

## 限界

- 有限計算であり、Smax = 211,953,503,751 を超える範囲 (および mult > 200)
  には主張しない。13 残り mult の FO は > 2.1195e11。
- 11x11 空盤の値とは独立。verdicts 不消費・生成領域不編集 (本セッション慣例)。

## ファイル

- `scripts/ladder_scan_461k.js` — engine (出版 ladder_scan.js の TRIAL_BOUND のみ改変、diff 1 行)。
- `output/report_4_211953503751.txt` — engine finish レポート。
- `output/analysis_4_112fo.txt` — 派生統計 (maxf 分布、min-hit 表、
  ターゲット結果表、新 class 6 個の全行)。
- `output/combo_verify_fo3.txt` — FO(45)/FO(90)/FO(112) の構成的検証。
- `output/engine_check_461k.txt` — 改変 engine の等価性・交叉証拠。
- `output/cand_4_211953503751.meta.json` — 候補生成メタデータ。
