# AG(2,7) full cap census + size q-1 slot (declaration copy)

宣言 log (main): `research/log/2026-11-29-ag2q-oddchar-q7-census-qminus1-slot-declaration.md` (commit `946fd131`, HEAD pin `d1b8d49a`).

宣言時の事前登録:
- サイズ7 cap 51,744 個・joint {u0,不完全:49,392, u1,完全:2,352} (K1422 出版 dfs7_caps.txt との照合)
- サイズ8 cap 6,174 個・すべて完全・external 切断 (K1423 perT[0])
- secant 切断の個数 = perT[2] = 8,232・それぞれ u=2・完全 (K1422 定理4)
- 完全 cap のサイズは 6..8 のみ (m(7)=6・サイズ<6 に完全なし・サイズ9以上 cap は PG arc 上限 q+1=8 により存在しない)
- 主判定 (開放): 完全サイズ6 cap の集合と secant 切断 8,232 個の集合が一致するか (完全=secant 切断なら q−1 slot はこれで q=7 有限全数記述、超過があれば新族の発見として分類)

結果: 主判定は「超過あり」。完全サイズ6 cap は 271,656 個で、secant 切断 8,232 のほか
非conic 6-cap 263,424 個 (すべて u=0) が存在。定理A/B (PROOF.md) でこの構造を
奇数q一般の二分法として定式化・q=7 で全数検証。事前登録の較正値はすべて一致。
