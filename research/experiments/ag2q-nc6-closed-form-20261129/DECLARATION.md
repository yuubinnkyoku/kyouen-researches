# 宣言: ag2q NC_6(q) 閉形式 (仮K1432)

- single-owner / publish-then-execute。本宣言の時点で main HEAD pin は `3790bd1e82f618b0ce1aa0511bf93ffeb3d6303f` (K1431 completion)。
- 主対象: AG(2,q) の6-capのうち円錐曲線に含まれないものの個数 NC_6(q) (K1427/K1429/K1430 で q=7/8/9 の有限値が出揃い、K1429 resume (b)・K1430 completion resume (b) の未着手項目)。
- **組成定理 (既出版要素+新補題)**:
  - K1430 Theorem 1 [PROVEN]: #PG 6-arcs = q²(q³−1)·C(q+1,5)·(q²−9q+21)/6。
  - K1430 Lemma C [PROVEN]: #AG 6-caps = #PG 6-arcs·(q²−5q+10)/(q²+q+1)。
  - K1429 Theorem A [PROVEN・char-free]: 円錐の∞直線交点数別個数 N_0=q³(q−1)²/2・N_1=q²(q²−1)・N_2=q³(q²−1)/2。
  - **新補題L1**: 6-cap を含む円錐は非退化かつ一意 (退化円錐は直線の和で3点共線を強制; 相異なる2つの既約2次曲線の交点は高々4 (Bézout)。
  - 従って #conic型6-cap = N_0·C(q+1,6)+N_1·C(q,6)+N_2·C(q−1,6) で **NC_6(q) = #AG6(q) − conic型(q)** が閉形式として組成される。
- 事前登録 (反証可能):
  1. 較正 (既出版の全数値・ゼロ逸脱): NC_6(4)=48 (K1423: 全6-cap hyperoval型・conicは5点で不可)・NC_6(5)=0 (K1423: 全1,000個がconic型)・NC_6(7)=263,424 (K1427/K1430)・NC_6(8)=2,878,848 (K1429: hyperoval 1,919,232+完全 959,616)・NC_6(9)=20,030,976 (K1430)。
  2. 新規bookkeeping (閉形式の値・全称主張ではない): NC_6(11)・NC_6(13)・NC_6(16)・NC_6(25) を計算し、#AG6 の整除性 (q²+q+1 割り切り) を q=4..64 の全素数冪で機械検査。
  3. conic型の較正: q=9 conic型6,259,680 = N_0·C(10,6)+N_1·C(9,6)+N_2·C(8,6) (K1430 出版値)・q=8 conic型1,279,488 = K1429 出版値・q=7 conic型197,568 = K1427 出版値。
  4. 独立検証: 円錐個数 N_i を2次形式全列挙で直接再計算 (q=4,5,7,8,9) し、conic型を円錐ごとのC(k,6)の直接総和で独立に導出。q=7 は AG 6-cap 総数460,992をDFSで直接再計算して #AG6 公式を再較正。
  5. 宣言偏差があれば PROOF.md に全件開示。
- 実験dir: `research/experiments/ag2q-nc6-closed-form-20261129/`。完了時に MANIFEST・README・PROOF・完了log・K項目 (仮番号) を出版。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費 (有限幾何のbookkeepingのみ)。
