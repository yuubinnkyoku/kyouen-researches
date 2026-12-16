# X2 — 外部変異（2010z xcheck・スクラッチコピー12種・出版kit無接触）

出版scriptのテキスト置換で変異を作成し、それぞれ単独実行して検出状況を記録。
「KILL」= 少なくとも1チェックが FAIL して rc=1。

| 変異 | 置換 | 結果 | 検出経路 |
|---|---|---|---|
| MUT-A-pin-P70 | `assert Plo[70] == 273532060494346` → `...347` | **KILL** | CHK-CONSTS FAIL（P_lo(70) 273532060494346） |
| MUT-B-budget-denom | `b2 = (56065*E12)//204` → `//205` | **KILL** | CHK-CONSTS FAIL（273487804878048） |
| MUT-C-no-closure | 閉条件 `if sum==0 and sum==0:` → `if True:` | **KILL** | CHK-ENUM70 + CHK-K4-STRUCTURE FAIL（polygon does not close） |
| MUT-D-cyclic-true | `def cyclic(vertices):` 冒頭に `return True` | **KILL** | CHK-ENUM70 FAIL（k=4 cyclic 4 候補）+ CHK-CONTROL-NEG FAIL |
| MUT-E-angle-rev | `return hp - hq` → `return hq - hp` | **BENIGN** | 全計数恒等（下記注記） |
| MUT-F-pin-P71 | `Plo[71] == 279363012389191` → `...192` | **KILL** | CHK-CONSTS FAIL |
| MUT-G-budget-plus1 | `num = (4*(n_board-1)*408 - 239*k)` → `... + 408` | **列挙爆発** | SIGKILL（OOM）・完了せず |
| MUT-H-domain-53 | `analyze(70, 70, [4,3,2], 50, ...)` → `53` | **BENIGN** | 計数 28/4740/122288/476 完全不変 |
| MUT-I-t2-bound | `bound2 = bound - E12` → `bound2 = bound` | **BENIGN（check-level）** | データレベル: t2 enumerated 476→122288・closed 0→920・cyclic 0 |
| MUT-J-flo12-off1 | `math.isqrt(v2*E12*E12)` → `+ 1` | **KILL** | CHK-CONSTS FAIL（P_lo(70) 273532060494416） |
| MUT-K-closure-or | 閉条件 `and` → `or` | **KILL** | CHK-ENUM70 + CHK-K4-STRUCTURE FAIL |
| MUT-L-units-drop | units から `(0, -1)` を削除 | **BENIGN** | t2 closed = 0 のまま（閉候補がそもそも存在しない） |

## 注記

1. **MUT-E は感度欠損ではない（数学的理由の同定）**: angle_cmp の半平面優先順位
   交換（half 0 ↔ half 1）はソート列の**巡回回転**にすぎない（各半平面内の
   cross-product 順序は保存・[half1] + [half0] は正しい角順の π からの
   再開になる）。角ソート累積多角形 A(W) は平行移動差を除いて不変なので、
   全計数（28/4/0・4740/28/0・122288/184/0・476/0/0）が恒等であり、
   陽性対照も PASS する。実測で確認済み。
2. **MUT-G**: 予算 +1（10⁻¹² 単位で +10¹²・窓幅 0.1248 → 1.1248）で
   有効クラスベクトルが急増し列挙が爆発（SIGKILL/OOM）。k=4 の窓が
   タイトであること（28 = C(8,6) が境界値）の裏付け。
3. **MUT-H は 1945z の MUT-E/E2 と相補**: 定義域を 53 に広げても計数不変
   （床和 bound が √53 クラスを自動枝刈り）、29 に狭めると KILL
   （1945z実測）。つまり定義域制限 ≤50 は「広げても壊れず・狭めると壊れる」
   安全な向きの仮定。
4. **MUT-J の値は P_hi(70) と一致**: flo12 に +1 したときの P_lo(70)
   = 273532060494416 は K2533/K2539 の公刊 P_hi(70) = 273.532060494416
   と文字列一致。1e-12 床の +1 が上側規約を再現しており、出版の
   二精度規約（P_lo/P_hi）の内部整合を示す副次的確認。
5. MUT-I は 1945z の MUT-G と同一の観察（t2 の −10¹² 忘れは check-level
   を素通りする）で、データレベル（t2 closed 0→920・cyclic 0）で検出可能。
   kill の結論は両側で不変。
