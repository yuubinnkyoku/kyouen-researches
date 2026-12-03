# w95b: f=2 (q = p²) パターン理論・Merge Lemma・崩壊表 k=4..28

実験日: 2026-12-03。高速レーン（w95 第2セッション・w95b）。
f=1（q = p 素数）レーン（K1567..K1571）が確立したパターン理論の
**素数冪への拡張**のうち、最初の非自明ケース f=2（q = p²）を扱う。

## 内容

1. **f=2 パターン理論**: p > k のとき類多項式は r = p mod L(k) の
   パターン（NPGL: A_d/B_d 座標、GSPLIT: ε 座標）の確定関数（定理 P・無条件）。
   f=2 固有の構造補題（24 \| p²−1、v2(p²+1) = 1）により許多の座標が
   定数化し、f=1 に比べ崩壊数が激減（k=16: 48→8、k=24: 32→4、
   k=4/5 は単一多項式）。崩壊数・最小周期表を k=4..28 で確定。
2. **Merge Lemma（全称証明・f 非依存）**: d = k の項別商は分裂・非分裂
   とも φ(k)/(2k)。3 行証明。f=1 レーンが観察した k=17..32 の merge 商
   16 値がすべて φ(k)/(2k) であることを確認し、一般証明に昇格。
   NPGL の (A_k,B_k) フリップ merge に加え、GSPLIT の ε フリップ merge
   （k 奇数）も予言・検証。
3. **機械検証 6 系統**: anchors 26/26（w82/w83 公表値・q=127 転写誤り
   flag つき）、census 7/7（GF(p²) ブルートフォース）、fit 381 多項式・
   2,076,584 厳密評価・0 失敗（単射性と merge を k=4..28 で確認）、
   symbolic 3,596 照合・0 失敗（k=4..9 閉形式・補間非依存）、
   xcheck 36/36（symbolic == fit 係数一致）、Merge Lemma 恒等式 25/25。

## ファイル

- `w95b.js`: エンジン（BigInt Burnside）+ 6 モード
  (`anchors|census|census1|patterns|fit|symbolic|xcheck`)。
- `proof.md`: 数学的内容（類データ再導出・定理 P・補題 M の証明・結果表・検証・限界）。
- `outputs/`: 各モードの全出力。

## 再現

```sh
node w95b.js anchors   # 公表値照合 26/26（数秒）
node w95b.js patterns  # 崩壊・周期表と構造補題 170/170（数秒）
node w95b.js fit 4 16   # 128 多項式・1,079,872 評価・0 失敗（~13 秒）
node w95b.js fit 17 28  # 253 多項式・996,712 評価・0 失敗（~105 秒）
node w95b.js symbolic   # k=4..9 閉形式・3,596 照合（~1 秒）
node w95b.js xcheck     # symbolic vs fit 36/36（~1 秒）
node w95b.js census1 3 2 4 5 6   # q=9 census（GF(9) ブルートフォース）
node w95b.js census1 5 2 4 5 6   # q=25 census
node w95b.js census1 7 2 4       # q=49 census
```

census1 は `census1 p c k...`（q = p^c、k のリスト）。census は
生成元の点置換事前計算方式で、q=49 k=4 が最重（~2 分）。

## 結果の取り扱い

- 定理 P・構造補題・補題 M は全称証明。
- 崩壊数 = 多項式数（単射性）は k=4..28 の機械検証済み。
- f=2 の k=25..28 の値は本実験が初出（f=1 との比較列は K1570 まで）。
- 11×11 は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（慣例的開示）。

