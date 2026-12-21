# 2026-12-10 s11 長期レーン: e15 BigInt CF 拡張 — out-of-scope 判定セット 18 分岐確定、neither-orbit 上界 20,432 → 16,968

lane: 長期レーン (s11 後続・e13/e14 の直接の続き)
kit: research/experiments/e15-bigint-oos-branches-20261210/
item: K2040 (仮番号 K2039 から再採番 — 並走の第31セッションが先に K2039-e15-outofscope-judgment を出版したため・AGENTS 規約)
前回: e14 (K2038, 高速レーン)

## 出発点

e12 (K2036, Theorem B: realized ⟺ live ∧ principal) と e13 (K2037, 独立 CF
principal 機械)・e14 (K2038, pass-2 バグ修正) までで、判定範囲は
「4Δ′ < 2^53 の 57 分岐」に限られ、残る out-of-scope 38 分岐
(boundD3 計 20,020 類 = neither-orbit 上界 20,432 の支配項) は手つかずだった。
原因は e13CF の算術が double (4Δ′<2^53 で整数厳密) だから。
本 run は e13 の CF principal 機械を **BigInt 移植 (e15CF)** し、
Δ′ が 52〜95 bit の 38 分岐まで判定範囲を拡張した。

## 実装 (e15_block.js — 新規部分はこれのみ)

pinned e13 スクリプト (sha256 470589f0…) から行 1-682 (e11 core) と
行 684-1064 (e13 pre + CF 機関) を逐語抽出し、自作の e15 ブロックを連結
(make_e15.py が再生成・sha256 一致を機械検証)。e15CF は CF 状態 (P,Q) の
reduced cycle 歩行・窓歩行を全て BigInt 化 (floordiv・(D−P²)/Q も BigInt)。
qm 追跡・firing (周期代数) は mod-ℓ Number のまま (D 大小に非依存)。
pass-2 (転送行列) は K2038 が発見したバグを pinned e13 から共有するが、
本 run の判定 semantics は **principal = (hits > 0)** のみで pass-2 出力を
一切使わないため結果への影響なし (README に開示)。

実装較正: probe λ 表 38/38 が旧ビルド (env reset 前に較正済み) と完全一致。
pos(11629,1369) の S15c 判定行も旧ビルドと全列一致 (クロスビルド再現)。

## 較正 (S15a/S15b — mode cal, 2 実行 byte-identical)

- **S15a 合成較正**: e13 S7a と同一 scope で CF-principal 1,901 /
  brute 総当たり 1,889 / 構成的 1,901 / beyond cap 12 / no-prim 0 /
  max cycle 12 — e13 出版値と完全一致。brute は実装独立 ground truth
  (偽陽性 0・偽陰性 0)。
- **S15b 差分較正**: 57 分岐 36,920 類で e13CF (double) vs e15CF (BigInt)
  を全フィールド照合 — **不一致 0**。BigInt 単独で in-scope 全球値
  (pl=1060, census 301/301/46/412, unreal=11912, unres=0,
  maxlam=1,273,422) を pinned e12.log と完全一致で再現。

## λ 実測と判定セット選定 (probe2/lams2)

全 38 out-of-scope 分岐の first-live λ を測定 (probe cap 2M / lams cap 60M)。
probe2 (e15 出版版そのまま) は旧ビルド probe と 38/38 分岐で λ 全件一致
(クロスビルド再現性)。lams2 (出版版の lams モード・全 38 分岐) で 60M cap
まで測定。pos(9962,6997) の first-live λ=2,272,414 (principal=true) は高速レーン第30セッションの
period(√Δ′) 実測と一致した (初の first-live 直接実測)。

**選定はコスト基準 (boundD3 × 典型 λ)**: probe-resolved 15 分岐
(first-live λ≤2M) + lams-resolved かつ boundD3≤24 の 3 分岐
(pos(9962,6997) boundD3=4, pos(121138,35369) boundD3=4,
pos(46705,24578) boundD3=24) の **18 分岐** (boundD3 計 3,646)。
当初 16 分岐セットで選定していたが、lams 確定値を見直すと
pos(121138,35369)・pos(46705,24578) の 2 分岐は推定コスト ≲1 分で
除外根拠がないことを発見し、18 分岐に拡張した (公平性・網羅性の観点で
選定基準を「first-live λ≤12M」から「推定判定コスト」に修正)。

## S15c/S15d (mode oosb) — 判定セット 18 分岐 3,646 類の確定

2 走 byte-identical (run1/run2)。全 3,646 類判定・**unresolved 0**・BAD=0。

- S15c globals: branches 18, classes 10,773, live 6,864, live-hardFpp 3,646,
  judged 3,646, **pl=182, unreal=3,464**, neither=182, main/flip/both=0。
- per-branch exact neither: pos(11629,1369)=110, pos(10933,3265)=22,
  neg(8465,8356)=18, neg(24373,12356)=14, pos(28225,1261)=6, neg(13108,9113)=4,
  pos(53353,1405)=4, pos(9962,6997)=2, pos(121138,35369)=2、他 9 分岐 0
  (計 182)。
- **S15d: neither-orbit 上界 20,432 → 16,968**
  (exact 594 = in-scope 412 + out-of-scope 182、kept 16,374 = 未判定 20 分岐)。
  20,432 が初めて直接縮小した。

## 実行環境の教訓 (次回以降の運用)

- 前セッションでサンドボックス env reset により作業ファイル・実行中プロセスを
  全損した (stash を /home/user/work に置いたのが敗因・K1924 lesson 再違反)。
  本セッションは **stash を knowledge/_ 配下に置き**、e15_block.js を再実装
  (probe λ 表 38/38 一致で較正) してから全 run を実行した。
- 同一 turn 内なら `(setsid nohup CMD > log 2>&1 < /dev/null &)` で bash
  呼び出しをまたいでプロセス生存 (素の `nohup &` は呼び出し終了時に
  プロセスグループごと kill される)。turn をまたぐ env reset には耐えない。
- cgroup 1 core・oosb 1 走 ~9 分・cal 1 走 ~6 分・probe ~1 分。

## 並走第31セッションとの交差検証・K番号再採番

同時間帯 (0620-0700Z) の並走セッションが独立設計の「共有周期代数」CF 判定機
(e15-outofscope-judgment-20261210・K2039) で wave-1 13分岐
(boundD3 2,440 → exact neither 68・上界 20,432 → 18,060) を先に出版した。
本 run の直接 BigInt 歩行機 (18分岐) と 6分岐で exact neither 計数が**完全一致**
(pos(10933,3265)=22, neg(8465,8356)=18, neg(24373,12356)=14, pos(28225,1261)=6,
neg(13108,9113)=4, pos(53353,1405)=4) — 実装独立の交差検証成立。
本 run の18分岐セットは彼らの13分岐を包含し、採用上界は 16,968 (≤ 18,060)。
K番号は後着のため本 run の項目を K2039 → **K2040** に再採番した
(AGENTS 規約・main の既存 K2039 は不変)。

## 限界・次回課題

- 未判定 20 分岐のうち次回候補 (lams 確定・コスト中位):
  neg(286117,199172) (~4 分), pos(67405,17077) (~6 分),
  neg(142297,72164) (~11 分), pos(43165,397) (~13 分),
  neg(54793,38132) (~13 分) (単独 CPU 換算)。全 5 分岐で boundD3 計 2,342、
  1 時間セッションで oosb 2 走 + 余裕で確定可能な見込み。
- census main/flip/both の out-of-scope 完全化 (mode oos1)。
- neither 類 (out-of-scope 182) の明示座標構成 (mode constr)。
- check.py/build.py 未実行 (サンドボックス実行・repo checkout なし)。
- K2039 は仮番号。verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。
- **11×11 空盤は UNKNOWN のまま** (本結果は上界の縮小のみで勝敗を意味しない)。
