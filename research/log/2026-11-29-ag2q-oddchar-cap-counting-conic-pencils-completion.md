# 完了: K1428 AG(2,q) 奇数q cap計数・円錐pencil統一 (2026-11-29)

- 宣言: commit `563f2df86ff06e826863f541509272d89321cfba` (HEAD pin `047c906f`・事前登録表つき・publish-then-execute)
- kit出版: commit `353d5815b54169f1ac32a28a5ec7673458568985` — `research/experiments/ag2q-oddchar-cap-counting-conic-pencils-20261129/` に 15 file (PROOF.md, README.md, gf.js, census.js, conic_enum2.js, mult_check2.js, nc_probe_q9.js, verify_k1428.py, fresh_run.sh, MANIFEST.json, out/ 5件)
- fetch-back: 15/15 byte-exact (sha256 + wc -c 全一致, commit-pin raw CDN)
- fresh_run: FRESH-RUN OK (全再生成 約26s・verify ALL_OK・MANIFEST照合)

## 主結果 (K1428)

1. **L1/L2 [PROVEN・標数自由]**: 3-cap/4-cap は必ず非退化円錐曲線に含まれ、固定 cap を含む非退化円錐の個数 (多重度) は m_3=(q−1)², m_4=q−2 (q=5/7/9 で m_3=16/36/64, m_4=3/5/7 全標本一致)。退化元は pencil (点+直線対) と net (3直線) に完全分類。
2. **L3 [PROVEN]**: 5-cap を含む円錐は一意。よって #5-caps = conic(5)。
3. **T1 [PROVEN・奇数q全称]**: サイズ t (5≤t≤q+1) の conic-containing cap 総数は conic(t) = N_0·C(q+1,t) + N_1·C(q,t) + N_2·C(q−1,t)。N_i は円錐のアフィン類型別個数 (N_0/N_1/N_2 = 放物線型/1点at infinity型/2点at infinity型)。K1422/K1423/K1427 の既存計数 (q=5/7/11・q=9新確定) をすべて回収。
4. **T2 [PROVEN・奇数q全称]**: #3-caps = C(q²,3) − q(q+1)C(q,3) (初等直接式とも一致) = conic(3)/(q−1)², #4-caps = conic(4)/(q−2), #5-caps = conic(5)。
5. **T3 [PROVEN]**: NC_t(q)=0 for t≤5 (L1/L2/L3 による)。t≥q は Segre。q=9 の NC 6..8 は [HEURISTIC] (seed固定 20,000/サイズ): NC率 6:76%, 7:86%, 8:84%。NC_6(7)=263,424 は K1427 NC族と同定。
6. **[HEURISTIC] q=9 NC t=8 (=q−1)**: 16,859/16,859 すべて完全かつ u=0 — K1427定理A (非conic (q−1)-cap は完全) の q=9 裏付け + 「非conic完全(q−1)-cap の u=0」開放問題への強い支持。witness: `[6,12,28,30,43,52,64,67]` (point id = enc(y)·9+enc(x), GF(9)=GF(3)[t]/(t²+1), enc=3e_0+e_1)。
7. 事前登録表 (宣言時に出版) が全セル一致: q=5 (2000/6500/6600/1000), q=7 (16464/127596/444528/197568/51744/6174), q=9新確定 (#3/4/5 = 77,760/1,108,080/8,328,096, N=[23328,6480,29160]), q=11 (conic(11)=813,120, conic(12)=66,550 再現, #5-caps(11)=79,540,560)。

## 開発バグ開示 (PROOF.md §8)

1. 初版 q=9 を mod 9 環で実装 (GF(9) ではなく) → 再実装。
2. GF(9) 符号化で単位元リテラル誤用 (one=3, 2=6) が行列式判定を破壊 → F.one/TWO で修正 (素体は無影響)。
3. 多項式展開スクラッチ不採用 (零点数+勾配判定で置換)。
4. nc_probe 枝刈りバグ (p を通る全直線禁止 → s との直線のみに修正)。

## 検証

JS (census/conic_enum/mult_check/nc_probe) と Python (verify_k1428.py, 零点数+勾配判定の独立実装) の二重独立実装・V1..V5 ALL_OK・fresh_run byte再現・fetch-back 15/15 byte-exact。

## 次の実行候補 (レジューム)

- (a) NC_t(q) (6≤t≤q−1) の一般計数と「非conic完全(q−1)-cap の u=0」の証明 (T3の拡張)。
- (b) 偶数q版の N_i (hyperoval・q-arc がconicに乗らない偶数qでは L1-L3 がどう崩れるか)。
- (c) K1427 レジュームの q=128 u=3/u=4 探索 (長期レーン接続)。
- 宣言との差分: なし (事前登録表全セル一致)。

標準11×11空盤等はUNKNOWN・verdict不消費。
