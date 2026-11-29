# 2026-11-29 AG(2,7) 全サイズ cap census とサイズ6 (q−1) slot 完了log (K1427 仮番号)

- 宣言: `946fd131` (HEAD pin `d1b8d49a`) → kit part1 `2b68f854` (13 file: sources/docs/verifier/JSON outputs) + part2 `f34bf0b3` (3 file: complete cap lists 7/8 + secant cuts) + part3 `6f058a80` (input: K1422 dfs7_caps.txt copy, sha256 `05f014ed...` byte同一)
- fetch-back: **16/16 byte-exact** (MANIFEST sha256 全照合・commit pin `6f058a80`)
- fresh_run: **FRESH-RUN OK** (全出力削除→再生成→sha256 byte同一・verify ALL_OK。約8秒・決定性・乱数なし)

## 結果

1. **[EXHAUSTIVE] AG(2,7) 全 cap census** (サイズ0..8・総数 1,102,224・joint (u,完全) 全記録)。
   完全capスペクトラム {6:271,656, 7:2,352, 8:6,174}。**m(7)=6 全数確認**。
   cap個数: {1:49, 2:1,176, 3:16,464, 4:127,596, 5:444,528, 6:460,992, 7:51,744, 8:6,174}。
2. **定理A [PROVEN・奇数q全称]**: 非conicサイズq−1 cap は完全 (不完全→追加点→q-arc→Segre で conic内→矛盾)。
3. **定理B [PROVEN・奇数q≥7全称]**: サイズq−1 slot 二分法 — 不完全 ⟺ 円錐曲線切断の真部分集合 (放物線−1点/external−2点)。完全 = secant切断 (u=2, K1422定理4 q≥6) ∪ 非conic (定理A)。
4. **[EXHAUSTIVE] q=7 サイズ6 slot 4族分割** (族⟺(u,完全) 全数厳密対応):
   E6 172,872 (u0不完全) / P6 16,464 (u1不完全) / S6 8,232 (u2完全) / NC 263,424 (u0完全)。
   **宣言時主判定「完全サイズ6=secant切断のみか」は否** — 非conic完全6-cap 263,424個が主体 (新族)。
5. **[EXHAUSTIVE] q=5 境界**: 全6,500個のサイズ4 capが円錐曲線に含まれる (非conic 4-cap不存在) → q=5/q≥7 の差の完全説明。
6. 較正: サイズ7集合=K1422 dfs7_caps.txt 集合一致・joint一致、サイズ8=K1423 perT[0]、円錐計数 q7 16,758/perT[6174,2352,8232]・q5 3,100/perT[1000,600,1500]、q5 u-hist K1423一致。

## 検証

verify_q7.py (独立実装): V1 Python独立DFS census 全数一致 (全サイズ count/uhist/joint・サイズ7/8完全リスト)・V2 出版リスト全行再検査・V3 独立円錐census+secant集合一致+E6/P6計数一致・V4 q5全数・V5 横断整合 — **ALL_OK true** (ok:false ゼロ)。

## 開示

- 開発バグ: (a) 初版census_q7.js が49bit maskにJS bitwise (int32切断) を使用しtree爆発・OOMで即発覚 → BigInt全面採用。(b) q=5 perT予測値の誤記憶 ([3100,780,1560]と書いたが公式値は[1000,600,1500]・機械計算が正しく期待値側を修正)。
- out/complete_caps_size6.txt (271,656行・4.5MB) はサイズ方針で非出版。fresh_run.sh でbyte再生成・expected_sha256.txt で検証対象。
- K1427 は仮番号 (宣言時点 main は K1426 まで・fetch-backで再確認)。統合時に再採番判定。
- generated/ 再生成 (uv build.py) は本環境不可 (K1416/K1414 と同一の未実施事項・統合時に必要)。

## 次候補 (着手前に必ず最新main再取得・hourly並走注意)

- (a) 奇数q≥9 のサイズq−1 slot 計数の理論化 (4族分割の一般公式: E6/P6/S6 は閉形式可 = perT×二項係数だが NC (非conic) の計数が本質的開放。q=7 で 263,424 = 460,992−197,568)。
- (b) 「非conic完全 (q−1)-cap は u=0 か」(q=7 全数支持・一般未証明)。
- (c) 偶数qレーン: q=128 u=3/u=4 探索、u型別完全cap分類 (K1426 resume)。
- (d) K1421開放(ii) u=0 cap構造・K1419開放(b) secant-uniformity。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果は有限幾何 bookkeeping のみ)。
