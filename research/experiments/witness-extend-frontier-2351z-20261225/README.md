# witness extend6b UMAX=31 frontier sweep（2026-12-25）

高速レーン・固定幅 witness 前線の extend6（K0815 deep-removal column-extension）系一斉掃引。
新規に u>24 スキップを 32 ビットマスク上限の u≤31 まで引き上げた extend6b で、
4 フロンティア（(6,5) 6×32・(6,6) 6×26・(6,7) 6×23・(5,6) 5×23）と base 増強経路を走査した。
**全タスクで witness 0 件（限定的陰性・不在主張ではない）**。
下界・上界のいずれも更新なし。M_{6,5}∈[32,658]・M_{6,6}∈[26,495]・M_{6,7}∈[23,259]・M_{5,6}∈[23,245] は不変。

## 位置づけ

- K0815 extend6 の探索空間は「基底witness を off シフト → r 石除去 → unblocked 空セルへ
  追加 A（|kept|+|A| ≤ w(q−1)−1）」で、u>24（unblocked 空セル数が 32 ビットマスク上限超過）
  と maxA>6 の 2 スキップを「documented incomplete skip」としていた。
- 本実験の extend6b.js は u 上限を環境変数 `EXT6_UMAX` で 31 まで引き上げ可能にした
  （popc は元々 32 ビット対応・u≤31 で全ビット演算が健全）。`EXT6_SUBCAP` で per-task
  cand() 上限も設定可能（ヒット時は stats に subCapHit 記録・その task は不完備）。
  UMAX=24 では extend6 と bit-exact 同一挙動（対照で確認）。
- maxA>6 スキップは維持（cap ちょうどの基底では budget=r≤6 なので実質無害）。
  u>31 の葉はなおスキップされる（真の不完備残）。

## 較正（全 PASS・`outputs/calibration.txt`）

1. census アンカー 7 件: (5,12,6)=212, (5,15,5)=629, (5,23,6)=996, (5,27,5)=2355,
   6×23 q6=1890, 6×24 q6=2088, 6×25 q6=2302（K1217 新アンカー含む・全一致）。
2. base プール witness 29 件（本実験 `outputs/pool-manifest.json`・25エントリ中の重複排出を含む）
   が JS census-free verifyConfig で safe+maximal PASS。
3. 陽性対照: 6×22→6×23 q6 が出版実績どおり witness 再現（off0=35・off1=38・計73件・
   r=2..4/add=2..4・`outputs/control-6x23q6-from22-dedup.jsonl`）。
   73件すべて Python Fraction 独立検証器でも PASS（`outputs/control-python-verify.txt`）。
4. 出版 witness 再検証: K1216 6×31 q5 witness（w6x31q5_L2shift1.json）を JS・Python
   両系統で再検証 PASS（`outputs/k1216-w6x31-reverify.txt`・rows [4,4,4,4,4,3] 一致）。
5. extend6b の UMAX=24 既定挙動は extend6 と同一（上記対照で stats 完全一致で確認）。

## 結果（全タスク統計: `outputs/task-stats-summary.json`・生ログ `outputs/logs/`）

フロンティア直接攻撃（base はすべて cap ちょうど・budget=r・集計は task-stats-summary.json）:

| 対象 | base | r | UMAX | tasks | 総leaves | 総subsets | witness |
|---|---|---|---|---|---|---|---|
| 6×32 q5 | 6×31 (K1216) | ≤6 | 31 | 2 | 290,998 | 621,471 | **0** |
| 6×26 q6 | 6×25 (K1217) | ≤4 | 24 | 2 | 55,682 | 261,102 | 0 |
| 6×26 q6 | 6×25 (K1217) | ≤6 | 24+31 | 3 | 1,864,848 | 16,751,965 | **0** |
| 6×26 q6 | 6×24 ×2 (K1215系) | ≤4 | 24 | 6 | 167,046 | 185,739 | **0** |
| 6×23 q7 | 6×22 (2026-11-27) | ≤4 | 24+31 | 4 | 238,144 | 75,088,938 | **0** |
| 6×23 q7 | 6×21 | ≤4 | 24 | 3 | 178,608 | 3,963,981 | **0** |
| 6×23 q7 | 6×20 | ≤4 | 24 | 4 | 238,144 | 1,031,456 | **0** |
| 6×23 q7 | 6×22 | ≤5 | 31 | 2 | 768,336 | 516,936,540 | **0** |
| 5×23 q6 | 5×22 (K0852) | ≤6 | 31 | 2 | 380,102 | 125,996,690 | **0** |
| 5×23 q6 | 5×21 | ≤6 | 31 | 3 | 570,153 | 46,480,624 | **0** |
| 5×23 q6 | 5×20 | ≤6 | 31 | 4 | 760,204 | 173,960,312 | **0** |
| 5×23 q6 | 5×22/21/20 | ≤4 | 24 | 9 | 116,559 | 1,050,779 | 0 |

フロンティア直接攻撃の総計: 計962,329,597 candidate（subsets 総和・対照・moot・base増強を除く・44タスク）。



base 増強（中間幅の witness 生成を extend6 で試行・すべて 0 件）:

| 経路 | base | r | UMAX | witness |
|---|---|---|---|---|
| 6×24→6×25 q6 | 6×24 ×2 | ≤4 | 24 | **0**（6×25 base は増えず） |
| 6×21→6×22 q7 | 6×21 | ≤4 | 24 | **0**（6×22 base は増えず） |

注記（moot・参考記録）: (6,8) 6×18→6×19 r≤4 UMAX24 も走査して 0 件だが、
6×19/20/21 q8 欠損極大非存在は K0818/K0819/K0829 で既に証明済みのため
この結果はフロンティアに影響しない（M_{6,8}=19 exact は不変・再実行不要の記録）。
同様に 6×29→6×31・6×30→6×31 q5 の 0 件も 6×31 witness が K1216 で既知のため
フロンティアには影響しない（セッション序盤の目標設定誤りの記録・後述）。

## 解釈（観察・非主張）

- 4 フロンティアとも「既知 witness の ≤6 除去 + ≤6 追加（u≤31）近傍」に witness は無かった。
  K1216 の 6×32 bounded-edit 陰性（r0s/r1a1/r2a1/r3a1/r4a1 完全 + t2 部分）と
  本掃引（r≤6・add≤6・u≤31・多基底・多off）は互いに他方を含まない部分空間をカバーし、
  合わせて「6×32 witness は既知基底のより深い編集近傍にも無い」観察が強化された。
- u≤31 引き上げの実効: (6,6) 25→26 で subsets が 128k→8.1M（63倍）、
  (5,6) 22→23 で 299k→63.0M（210倍）に増え、それでも candPass=0。
  u>31 の葉が依然として大多数（uOverflow 参照）であり、u>31 を扱うには
  64 ビットマスク化（BigInt 或いは 2×32 ビット分割）が必要で次レーン課題。
- base 増強の失敗パターン: 6×24→25・6×21→22 のいずれも extend6 r≤4 では
  1 つも新 witness を生成しなかった。既知の 6×25/6×22 witness は class-split SAT が
  発見しており、列拡張では到達できない構造の可能性（観察）。

## セッション運用記録（引き継ぎ）

- セッション序盤、前回セッション要約のフロンティア表（M_{6,5}≥31・前線 6×31）を信用して
  6×30→6×31 を走査したが、K1216（2026-11-22 出版）で 6×31 witness が既に存在し
  真の前線は 6×32 だった。**要約ではなく repo の K item で前線を必ず確認してから
  目標設定すること**（本セッションの主要教訓）。
- 6×32 は K1216 の t2（rem3add2 targeted-complete）が c009@off3 のみ完走・
  残り 23 base が checkpoint resume 可能な状態で放置されている（要確認）。
- extend6b の u2531 計測は UMAX<31 のとき「スキップ葉のうち u≤31 の個数」を数える
  （UMAX=31 では自明に 0）。README 表の u2531 は UMAX=24 実行の記録。
- 並走: push 直前に最新 main を再取得し、K 番号・追記の衝突を確認した
  （本実験は K item を新設しないため K 番号衝突リスクなし）。

## 非主張・境界

- すべての 0 件結果は「基底プール相対・指定した (r, add, u, off) 範囲の限定陰性」であり
  欠損極大 witness の不在証明ではない。u>31 葉・maxA>6 葉・基底プール外の構造は未走査。
- 標準 11×11 空盤・二石 root・S2・class 1/2/4・n11 系レーン: 非接触・UNKNOWN のまま。
- verdicts・claims の消費なし。下界・上界・mwq_stabilization.csv いずれも不変。

## 再現

```sh
# 較正（census アンカー + プール検証）
node scripts/calibrate.js
# 陽性対照（6×23 q6 witness 73件再現・extend6b は UMAX=24 既定で extend6 と同一挙動）
EXT6_ROOT=$PWD/ext6-root EXT6_SATJS=$PWD/scripts/row_deficient_sat.js node scripts/extend6b.js 6 6 22 23 0 4
python3 scripts/verify_witness_jsonl.py ext6-root/outputs/control-6x23q6-from22-dedup.jsonl
# フロンティア掃引の例（6×32・r≤6・u≤31）
EXT6_UMAX=31 EXT6_SUBCAP=400000000 EXT6_ROOT=$PWD/ext6-root EXT6_SATJS=$PWD/scripts/row_deficient_sat.js \
  node scripts/extend6b.js 6 5 31 32 0 6
# 全タスク統計の再収集
node scripts/collect_stats.js
```

依存: `row_deficient_sat.js`（K0810 core・pts/buildCensus/verifyConfig）は
`research/experiments/extend6-deep-removal-20261114/scripts/` の正本を使用（本実験は改変なし）。
`verify_rowcase.py`（Python Fraction 検証器）は
`research/experiments/witness-extension-kissat-20261114/scripts/` の正本を使用（改変なし）。
本実験の新規コードは `scripts/extend6b.js`（extend6 への UMAX/SUBCAP パッチ）・
`scripts/calibrate.js`・`scripts/verify_witness_jsonl.py`・`scripts/collect_stats.js`。
