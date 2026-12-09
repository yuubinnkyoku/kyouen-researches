# K1922 Addendum 2+3 実験キット: 3D小箱のGrundy・極大・guardセンサス拡張（m=6..8・(2,3,5)・(3,3,3)・(2,4,4)）

対応item: `research/knowledge/items/K1922-3d-small-box-census-gempty-rho3.md` Addendum 2・3
対応log: `research/log/2026-12-09-s11-lane-grundy-m6-m8.md`

## 内容

- **Grundy**: (2,2,6)・(2,2,7)・(2,3,4)294組族のg(∅)=1,0,1確定
  （dimbox.js 2^nマスクDP・dimgrundy_big.js ハッシュDP・verify_grundy*.py V1-V6
  の3独立実装一致）。g(∅)列 m=2..7 = 0,0,0,0,0,1,0（非単調・発見1予想のm=6反証）。
  **さらに(2,2,8)=0・(3,3,3)=1・(2,3,5)=0・(2,4,4)=0（Addendum 3・
  dimgrundy_big.js+verify_grundy_array.py/dimbox.jsの2実装一致・
  max gは8まで・単独局面のgは測定7箱すべてで一様）**。
- **極大・guardセンサス**: (2,2,8)・(2,3,5)・(3,3,3)・(2,4,4)
  （dimdfs.js・quadsはFraction厳密族・決定論性再実行一致）。
  容量 12/12/10/12 = K_circ（K1743/K1744）と4箱すべて一致。
  s値 8/8/7/7。**(2,4,4)でτ=4ブロック点が初出現**（32点・dichotomy PASS・
  verify_tau_witness.pyで独立確定）。
- **(2,3,4)禁止組erratum**: 292→294組（check_quads_exact.pyの全系測定で
  (2,2,m)族以外は浮動小数点述語が過少計数であることを確定）。

## ファイル

- `scripts/`: 生成・探索・検証の全コード。
  - gen_quads.py（float慣例）/ gen_quads_exact.py（Fraction厳密）
  - dimbox.js（2^nマスクDP Grundy）/ dimgrundy_big.js（ハッシュDP・n≤32）
  - dimdfs.js（canonical DFS極大+guard・n≤32・n>32でthrow）
  - dumpsafe.js（2^n配列binダンプ・n≤28・g1も計算）
  - dumpsafe_dfs.js / dumpsafe_big.js（DFS binダンプ・n≤32・
    後者がAddendum 3の(2,2,8)/(2,3,5)/(2,4,4)検証に使用）
  - dim_maximal_dfs.py（Python DFS・float慣例）/ dim_maximal_dfs_exact.py（厳密）
  - v1/v2（dim_grundy_census*.py）はk1918実験dir参照
  - verify_grundy.py / verify_grundy_exact.py（V1-V6独立検証・dict/set版）
  - verify_grundy_array.py（bisect版V1-V6・6M級でもOOMしない・Addendum 3）
  - verify_witness.py / verify_witness_exact.py（証人安全+極大の直接検証）
  - verify_tau_witness.py（guard証人のb・G・τ厳密独立計算）
  - check_quads_exact.py（float vs Fraction全組比較）
- `output/`:
  - quads_*.json / quads_exact_*.json（禁止4点組・maskリストつき）
  - box_2_2_5/2_2_6/2_2_7/2_3_4/2_3_4_exact.json（dimbox.js Grundy出力）・
    box_3_3_3.json（dimbox.js全マスクDP・(3,3,3) Grundy+guard・Addendum 3）
  - box_2_3_5_exact.json / box_2_4_4_exact.json / box_3_3_3_exact.json・
    dfs_2_2_8.json（dimdfs.js出力・guardセンサスつき）
  - maximal_2_2_8.json / maximal_2_3_5_exact.json / maximal_2_4_4_exact.json /
    maximal_3_3_3_exact.json（dim_maximal_dfs.py float族・Addendum 2時点の
    独立DFS一次資料）・maximal_2_3_4_exact.json（294組族Python DFS）
  - pydfs_exact_2_2_8/2_3_5/2_4_4/3_3_3.json（dim_maximal_dfs_exact.py・
    Fraction厳密独立DFS・4箱すべてdimdfs.jsと完全一致・Addendum 3）
  - g1_*.json（単独局面g）・gbig_2_2_7.json（ハッシュDP較正）・
    gbig_2_2_8/2_3_5/2_4_4.json（Addendum 3のGrundy・g_single全点列挙）・
    gbig_3_3_3.json
  - 検証ログ（verify_*.log・*_fresh.log・determinism_check.log・
    check_quads_exact.log）
- K1922本文の5箱資料（dim_census5.json・dim_pairing_guard.json・
  guard_226_234.json・maximal_2_2_6/2_2_7/2_3_4.json）はk1918実験dir。
- `.bin`（安全族バイナリ）は容量省略のため除外。dumpsafe*.jsで再生成可能。

## 検証の考え方

- 幾何述語はすべてFraction厳密（有理数演算のみ・引数順非依存）。
  測定7箱ではfloat慣例は(2,2,6)/(2,2,7)/(2,2,8)のみ厳密族と一致
  （他4箱は過少・check_quads_exact.log）。
- 探索は全安全集合をちょうど1回訪問するcanonical DFS（dfs_nodes=|安全族|）。
- 極大ヒストグラムはJS/Python 2実装で一致（(2,2,8)/(2,3,5)/(3,3,3)/(2,4,4)
  の4箱がpydfs_exact_*.jsonで厳密一致・(2,3,4)はmaximal_2_3_4_exact.json）。
- Grundyは3実装一致+V1-V6独立検証（別環境再実行ALL PASS・
  Addendum 3の3箱はbisect版V1-V6で2実装一致）。
- guard証人（τ=3・τ=4含む）は安全・極大・τ値までFraction厳密で直接検証。
- 決定論性: dimdfs.js再実行で数値完全一致（相違はruntime_sのみ）。

## 再実行

```sh
python3 scripts/gen_quads_exact.py 2 4 4
node scripts/dimdfs.js output/quads_exact_2_4_4.json        # 極大+guard
node scripts/dimgrundy_big.js output/quads_2_2_8.json        # Grundy
python3 scripts/dim_maximal_dfs_exact.py 2 4 4               # Python独立
python3 scripts/verify_witness_exact.py 2 4 4 output/box_2_4_4_exact.json
python3 scripts/verify_tau_witness.py 2 4 4 output/box_2_4_4_exact.json rho4 size12
```

## エピステミック状態

有限完全列挙の確定値。全称主張なし。check.py/build.py未実行
（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。
