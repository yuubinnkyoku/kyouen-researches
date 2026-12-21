# K1429 完了ログ: 偶数q円錐pencil cap計数・標数自由化

- 日時: 2026-11-29
- 宣言: commit `d967484e` (HEAD pin `e4fe0242`)。実行時 HEAD 再取得: `d967484e` (並走なし)。
- 実験dir: `research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/`
- knowledge item: `research/knowledge/items/K1429-ag2q-evenchar-conic-cap-counting-charfree.md`

## 結果 (宣言値との照合、28 checks 全PASS)

1. **定理A [PROVEN・標数自由・全素数冪 q≥3]**: N_0=q³(q−1)²/2, N_1=q²(q²−1),
   N_2=q³(q²−1)/2 が全素数冪で成立。N_1 正規形 X²+dXZ+eYZ+fZ² の非退化⟺e≠0、
   N_2 正規形 XY+dXZ+eYZ+fZ² の非退化⟺f≠de を q=4,8,16 全係数で機械確認。
   Node 勾配census・Python 桁ごとGF零点数census (二重直線排除) が独立に一致:
   N(4)=[288,240,480], N(8)=[12544,4032,16128], N(16)=[460800,65280,522240]
   (= q⁵−q²)。
2. **定理B**: K1428 L1/L2/L3 + 定理A → T1/T2 全素数冪へ。K1428 開放問題を肯定的に解決。
   q=4: census [1,16,120,480,840,288,48]、多重度 m=9/2/1 全数一様。
   q=8: census (0..10) が K1421 出版 per_k と全セル一致、多重度 m=49/6/1 全数一様
   (37,632/404,544/2,145,024 個すべて)。
3. **t=6 三分岐 [EXHAUSTIVE]**: q=4 hyperoval 168 (古典値)、48/48 の6-cap が
   hyperoval 内。q=8: 4,158,336 個の6-cap 全数 = conic 1,279,488 + hyperoval(非conic)
   1,919,232 + 中間(7..9) 0 + 完全PG 6-arc 959,616 (全数 AG-maximal、K1421 AG最大
   6-cap数と一致)。witness 5件は Node/Python 両系で検証。
4. **[HEURISTIC]**: 非conic 6-cap 標本10,000 (seed 42): 最大拡張 {6:3341, 10:6659} の
   二値のみ (全数分類が厳密に裏付け)。
5. **独立検証**: Python verify_k1429.py (V1 円錐census q=4,8 / V2 q=4 cap census
   (DFSなし) / V3 q=4 多重度 / V4 q=8 #3/#4 直接計数 (C(64,4) 全走査) / V5 witness)
   すべて ok。byte再現性: fresh_run 2回実行で out/*.json sha256 全一致。
6. **開放問題** (PROOF.md §4): 中間層ゼロの一般偶数q化、NC_6(q) 閉形式、
   完全6-arc 959,616 の理論的導出、q=16 cap census は長期レーン。
7. **バグ開示** (PROOF.md §5): 開発過程5件 (evalF x²、idOf z=0 正規化、inv べき指数、
   標本の最小/最大到達サイズ、isCap 自己マスク)。最終kitは全修正済み・
   独立実装で同一値により結果への影響なし。

規約: 有限計算と全称の区別明示。11×11 系は全時点 UNKNOWN・verdict 不消費。
