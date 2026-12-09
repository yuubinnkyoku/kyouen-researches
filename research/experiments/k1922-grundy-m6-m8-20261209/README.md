# k1922-grundy-m6-m8-20261209 — 3D曲線q=4小箱のGrundy・極大・guardセンサス（m=6..8・新3箱）

K1922（3D小箱センサス）Addendum 2 の一次資料。2026-12-09 s11高速レーン。

## 内容

- (2,2,6)・(2,2,7)・(2,3,4)の全Grundy値（g(∅)・g_hist・max_g）。
  g(∅)=1,0,1（(2,3,4)は294組族）。g(∅)列 m=2..7 = 0,0,0,0,0,1,0（非単調）。
- (2,2,8)の極大・guardセンサス（s=8・容量12=K_circ飽和値・6,454,832ブロック点二分法PASS）。
- (2,2,7) guardセンサス（1,569,400ブロック点二分法PASS）。
- 新3箱 (3,3,3)・(2,3,5)・(2,4,4) の極大・guardセンサス（Fraction厳密468/551/808組族）。
  (3,3,3)のGrundy値 g(∅)=1。(2,4,4)でρ=4初出現。(2,3,5)でb_max=8。
- (2,3,4)公表値（292組族）のerratum: 正しく294組族（浮動小数点円心計算の
  引数順依存による見落とし2組）。全箱の浮動小数点慣例 vs Fraction厳密の
  比較が check_quads_exact.log。

## 実装（3独立系）

- `dimbox.js` — 2^nマスクDP（n≤24）。(2,2,5)公表値と全面一致較正済み。
  box_2_2_*.json / box_2_3_4*.json（Grundy・guard・パリティ公式・拡大一意性）。
- `dimdfs.js` — canonical DFS極大・guardセンサス（任意n≤32・int32正規化済み）。
  (2,2,6)/(2,2,7)で公表Python DFS値と完全一致較正。dfs_2_2_8.json・box_3_3_3_exact.json等。
- `dimgrundy_big.js` — DFS+開番地ハッシュmex DP（大きい箱のGrundy）。
  (2,2,7)でdimbox.jsと完全一致較正。gbig_*.json。
- `dim_maximal_dfs.py`（公表Python実装・浮動小数点述語）と
  `dim_maximal_dfs_exact.py`（Fraction厳密述語版）。
- `gen_quads.py` / `gen_quads_exact.py` — 禁止4点組のマスクJSON生成（浮動小数点/Fraction）。
- `dumpsafe.js`（2^n版）・`dumpsafe_dfs.js`（DFS版） — 安全マスク族のUint32バイナリダンプ。
- `verify_grundy.py` / `verify_grundy_exact.py` — 安全族ダンプへの独立検証V1-V6
  （節点数・直接安全・下方閉性・極大ヒスト・独立mex DP・win/loss帰納）。
- `verify_witness.py` / `verify_witness_exact.py` — 証人直接検証（安全+極大+ρ条件）。
- `check_quads_exact.py` — 浮動小数点慣例 vs Fraction厳密の全C(n,4)組比較。

## 検証結果（要約）

- verify_226/234/234exact/333exact.log: V1-V6 ALL PASS
  （226・234exact・333exactはフル、227はV2のみ5万サンプル）。
- verify_witness_228.log・verify_witness_newboxes.log: 全証人PASS
  （新3箱は54検査・ρ=4証人のmin-τ≥4含む）。
- (2,2,8)のPython独立DFS（dim_maximal_dfs.py 2 2 8）との極大ヒストグラム一致は
  maximal_2_2_8.json（292/294問題なし: (2,2,8)は浮動小数点==Fraction厳密）。
- K1743実験JSON（cap_*.json）の禁止組数 294/468/551/808 は本dirの
  Fraction厳密族と完全一致（K1743は最初から厳密族で計算済み）。

## 再現

```
python3 scripts/gen_quads_exact.py 2 3 4        # 294組族
node scripts/dimbox.js output/quads_exact_2_3_4.json > box.json
node scripts/dimdfs.js output/quads_exact_3_3_3.json > box333.json
node scripts/dimgrundy_big.js output/quads_exact_3_3_3.json > gbig333.json
node scripts/dumpsafe_dfs.js output/quads_exact_3_3_3.json safe.bin
python3 scripts/verify_grundy_exact.py 3 3 3 safe.bin gbig333.json maximal333.json <safe数> --full
```

エピステミック状態: 全数値は有限完全列挙の確定値。(2,2,8)のGrundy値は
gbig_2_2_8.json（計算完了時に同梱）。check.py/build.py未実行
（repo checkoutなし・慣例開示）。
