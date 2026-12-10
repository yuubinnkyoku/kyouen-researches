# 2026-12-10 e11: コアロック (DEAD3) による上界精密化 37,932→25,052 と 507 点検証

s11 高速レーン。e10 (K2028/K2029) の直接の後続。

## やったこと

1. **コアロック補題 (DEAD3)**: 実現方程式 (E) の付値解析から、
   v_p(aL)>v_p(cL)≥v_p(pq) な素数では実現点の成分が常に
   j_p=(v_p(cL)−v_p(pq))/2・z_p≡0 (mod p^{v_p(aL)−j_p}) に固定される
   ことを証明 (紙)。適用類型: 奇コア V≥2 (生存 1/S_p)、core-2 A≥2
   (生存 2/S₂)。V=1・A=1 は自明、v₂(pq)=2 は常に A=1 で対象外。
2. **e11 kit** (`research/experiments/e11-corelock-realization-20261210/`):
   e10 S8 センサスの独立再実装 + Δ₃ 列挙 + 412 e3 window 点・95 census
   代表点の類分類。2 実行 byte-identical、E11_TOTAL_BAD=0。
3. **結果**: heavy コア 20/95 分岐、Δ₃=13,190、neither 上界
   **25,052** (DEAD2∩DEAD3 重複 310 を per-branch で排除した正確和。
   単純差 24,742 は二重引きで誤り)。live 45,692。
4. **507 点検証**: ロック違反 0、DEAD2 補題違反 0、neither⟹MIXED∧hardFpp 4/4。
   **実現点は hardF/hardFprime/hardFpp に一切落ちない (0/503)**、
   both⟹PURE 48/48。MIXED 実現点は 2 単位 soft (j₂=t−1) 成分を伴う
   (K2012 soft-forcing と整合)。
5. **realizedHardFpp 列の意味が確定**: e10 S8 の同列は「window neither 点が
   到達した hardFpp クラス」(pos(89,17) の 2 類)。同分岐の census 点
   (cls=both) は hardFpp ではない。95/95 一意再現で確認。
   (pos(89,17) の census 4 点 = (±225492,±897804) cls=both、
   neither 4 点 = (±55,±219) は総当たりで再確認。)

## 判断メモ

- 当初 S5 に「実現点 ⟹ PURE」を課したら 96 点が MIXED で反発。
  これは検証側の誤期待: e10 の上界に必要なのは neither⟹hardFpp のみで、
  逆 (実現⟹PURE) は定理ではない。MIXED クラスは main/flip として実現
  できる (96 点) が cap-hard 両側は window 内で一度も実現していない。
- 上界の正確な和は per-branch で |DEAD2∪DEAD3| を引くこと。
  グローバル単純差は 310 クラスの二重引きになる。
- e10 realizedHardFpp の解釈が 2 通り読めた (census 実現 vs neither 到達)
  が、pos(89,17) の点分類で後者に確定。kit は後者の数え上げで 95/95 再現。

## 失敗・修正 (kit 開発中)

- branches_110.txt の行頭アンカー正規表現が 0 件 (行は `span | (w,r) | …`
  形式)、S14 bounds のトークン分割が branch と数値を別トークンに分割して
  0 件、sha256 ピン 2 件に転写 typo。いずれも修正済み。
- e3 search ログの chunk ヘッダは複数分岐を含むため、点の分岐帰属は
  chunk 先頭分岐ではなくインデント付き分岐サブヘッダで取る必要がある
  (誤帰属が neg(260,181) に 3 BAD を出した後に判明)。

## 残務・引き継ぎ

- **LMM/PQa による実現判定** (次の本命): f_z=[M,2z̃,(z̃²−Δ′)/M] の
  principal 形への proper 同値 ⟺ ±1 の原始表現で main/flip/both/neither
  が完全決定できる (理論は解析済み・未実装)。小 bound 分岐
  neg(377,197) 8, neg(3809,3137) 8, neg(5317,2965) 8, neg(949,493) 8,
  neg(1097,593) 16, pos(89,17) 24 から。neither 上界 25,052 のさらさら
  の直接縮小 (neither 確定・realized 確定の双方向) に直結。
- 「実現 ⟹ hardFprime なし」の理論化: 2 単位 soft-forcing で 2 単位分岐は
  説明済み。core-2 分岐 (2 がコア) では MIXED 実現が window 内にない
  (要拡大検証 or 証明)。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
  K2030/K2031 は仮番号 (AGENTS 規約・統合時に再採番可)。
- 11×11 空盤は UNKNOWN・verdicts 不消費。
