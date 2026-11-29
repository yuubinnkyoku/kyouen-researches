---
id: K1428
title: "AG(2,q) 奇数q cap計数の円錐pencil統一 (L1/L2/L3: m_3=(q−1)², m_4=q−2, 5-capは一意円錐・標数自由 / T1: conic(t)=N_0C(q+1,t)+N_1C(q,t)+N_2C(q−1,t) / T2: #3-caps=C(q²,3)−q(q+1)C(q,3)=conic(3)/(q−1)², #4-caps=conic(4)/(q−2), #5-caps=conic(5) / T3: NC_t=0 for t≤5) + q=9 #3/4/5-caps新確定・NC探査はt=8で16,859/16,859完全u=0"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- L1 (char-free): every 3-cap of AG(2,q) lies on a nondegenerate conic; multiplicity m_3=(q-1)^2; degenerate conics through a 3-cap are exactly pencils (point + line pair)
- L2 (char-free): every 4-cap of AG(2,q) lies on a nondegenerate conic; multiplicity m_4=q-2; degenerate conics through a 4-cap are pencils and nets (3 lines)
- L3: a 5-cap of AG(2,q) lies on exactly one conic; hence #5-caps = conic(5)
- T1 (odd q): conic-containing t-caps (5<=t<=q+1) = N_0*C(q+1,t)+N_1*C(q,t)+N_2*C(q-1,t), N_i affine type counts of conics; recovers K1422/K1423/K1427 counts
- T2 (odd q): #3-caps = C(q^2,3)-q(q+1)C(q,3) = conic(3)/(q-1)^2, #4-caps = conic(4)/(q-2), #5-caps = conic(5)
- T3: NC_t(q)=0 for t<=5 [PROVEN]; t>=q is Segre; NC_6(7)=263,424 identified with K1427 NC family
- q=9 newly established: #3-caps=77,760, #4-caps=1,108,080, #5-caps=8,328,096, N=[23328,6480,29160]
- [HEURISTIC] q=9 NC probe (seed-fixed 20,000/size): NC rate t=6:76%, t=7:86%, t=8:84%; all 16,859 NC 8-caps (=q-1) complete with u=0 (supports K1427 Theorem A and open u=0 problem)
relations:
- type: depends_on
  target: K1422
  note: T1 は K1422 定理4 (secant切断の完全⟺q≥2t+2) と Segre q-arc⊂conic を引用。q=5/7/11 conic 計数・perT は較正として回収・一致。
- type: extends
  target: K1427
  note: K1427 定理C (サイズq−1 conic-containing 閉形式) を T1 の t 一般化で回収。NC_6(7)=263,424 を同定。q=9 joint (E/P/S 不完全・NC完全u=0) が定理Aの q=9 裏付け。
- type: related
  target: K1423
  note: K1423 スペクトラム計数・円錐アフィン類型別個数 N_i の値を T1 の一般式で統一。
artifacts:
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/PROOF.md
  role: proof
  note: L1/L2/L3・T1/T2/T3 の証明・数値表・独立検証・バグ開示・開放問題
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/out/census_caps.json
  role: data
  note: q=5/7/9/11 cap census セル (事前登録表と全一致)
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/out/conic_enum.json
  role: data
  note: 円錐アフィン類型別個数 N_i・conic(t) 表
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/out/mult_check.json
  role: data
  note: m_3/m_4/m_5 多重度の全標本検証 (m_3=16/36/64, m_4=3/5/7)
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/out/nc_probe_q9.json
  role: data
  note: q=9 NC joint (t,complete,u) ヒューリスティック探査・t=8 完全かつu=0・witness
- path: research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/out/verify_k1428_out.json
  role: data
  note: Python 独立検証 V1..V5 ALL_OK
scope: L1/L2 は標数自由全称、L3/T1/T2 は奇数q全称、T3 の t≤5 は全称。NC 6..q−1 の計数と u=0 は一般未決定 (q=7 有限全数・q=9 ヒューリスティック)。実験数値は q=5/7/9/11 有限。
evidence: JS/Python 二重独立実装 (V1..V5 ALL_OK)・事前登録表全セル一致・fresh_run byte再現 (約26s)・fetch-back 15/15 byte-exact・開発バグ4件開示 (mod 9環→GF(9)再実装、GF(9)単位元リテラル誤用、多項式展開不採用、nc_probe枝刈り修正)。
---

# AG(2,q) 奇数q cap計数・円錐pencil統一

## 主張

1. **L1 [PROVEN・標数自由]**: AG(2,q) の任意の 3-cap は非退化円錐曲線に含まれる。固定 3-cap を含む
   非退化円錐の個数は m_3=(q−1)²。退化円錐は pencil (点+2直線) のみ。
2. **L2 [PROVEN・標数自由]**: 任意の 4-cap は非退化円錐に含まれ、多重度は m_4=q−2
   (q=5/7/9 で 3/5/7・全標本一致)。退化円錐は pencil と net (3直線) に完全分類。
3. **L3 [PROVEN]**: 5-cap を含む円錐は一意。よって #5-caps = conic(5)。
4. **T1 [PROVEN・奇数q全称]**: conic(t) = N_0·C(q+1,t) + N_1·C(q,t) + N_2·C(q−1,t) (5≤t≤q+1)。
   N_i は円錐のアフィン類型別個数 (放物線型/1点at infinity/2点at infinity)。既存の q=5/7/11 計数
   (K1422/K1423/K1427) をすべて回収し、q=9 を新確定 (#3/4/5 = 77,760/1,108,080/8,328,096,
   N=[23328,6480,29160])。q=11 は conic(11)=813,120・conic(12)=66,550・#5-caps=79,540,560。
5. **T2 [PROVEN・奇数q全称]**: #3-caps = C(q²,3) − q(q+1)C(q,3) = conic(3)/(q−1)²、
   #4-caps = conic(4)/(q−2)、#5-caps = conic(5)。
6. **T3**: NC_t(q)=0 for t≤5 [PROVEN]。t≥q は Segre。**[HEURISTIC]** q=9 の NC 6..8 は
   seed固定 20,000/サイズで NC率 76%/86%/84%。NC_6(7)=263,424 は K1427 NC族と同定。

## 帰結

- 奇数q の小サイズ cap 計数が閉形式で統一され、#3/4/5-caps は「円錐多重度で割る」だけで得られる。
- q=9 NC 8-cap (=q−1) は 16,859/16,859 すべて完全かつ u=0 — K1427定理Aの q=9 裏付けと
  「非conic完全(q−1)-cap の u=0」開放問題への強い支持。witness: `[6,12,28,30,43,52,64,67]`
  (point id = enc(y)·9+enc(x), GF(9)=GF(3)[t]/(t²+1), enc=3e_0+e_1)。

## 開放問題

- NC_t(q) (6≤t≤q−1) の一般計数、非conic完全(q−1)-cap の u=0 の証明。
- 偶数q では q-arc が conic に乗らない (hyperoval) ため L1-L3/T1/T2 のどこまで生きるか。
