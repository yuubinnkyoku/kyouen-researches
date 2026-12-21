# K1445 宣言: 標数2 対角線定理による u(S)=4 の全称不在と external h 偶数 max_u(4)=q−4 の全称確定 (高速レーン)

日時: 2026-11-30T03:40Z / 実行: 高速レーン (Vibe, GitHub API 出版のみ・publish-then-execute)
HEAD pin: `eef5299c` (宣言時点の最新 main。K1444 完了 log が HEAD・K1445 番号は main で未使用を items ツリーで確認済み)

## 主張 (仮番号 K1445)

PG(2,q), q=2^h。4-arc S の 3 対角点 D1,D2,D3 (対辺交点) と直線 ℓ について:

1. **補題M1** [PROVEN・全称]: matching 方程式 Ei ⟺ Di ∈ ℓ∞。#held = #{Di ∈ ℓ∞}。
2. **定理D (対角線定理)** [PROVEN・全称]: 標数2 では任意の 4-arc の対角点は
   相異なるかつ共線 (標準枠 e1,e2,e3,(1,1,1) の直接計算: 対角点 (1,1,0),(1,0,1),(0,1,1)
   は X+Y+Z=0 上)。よって任意の 4-arc と任意の回避直線 ℓ で
   **#held ∈ {0,1,3}, u(S) ∈ {3,5,6}, u(S)=4 は構造的に不在**
   (hyperoval・チャート非依存)。
3. **系1** [PROVEN]: K1444 観察D (external chart u=4 不在・q≤64 EXHAUSTIVE+CONJECTURE) を全称閉鎖。
4. **系2** [PROVEN]: u(S)=3 ⟺ 対角線 δ(S)=ℓ∞ (chart-parallelogram の幾何学的特徴づけ)。
5. **定理E** [PROVEN・全称]: external h 偶数で S={P(0),P(c),INF,N} (Tr(c)=1) は
   #held=1 → u=5。よって u=3 不在 (K1442) + u=4 不在 (定理D) と合わせ
   **external h 偶数 max_u(4)=q−4 が全称確定** (K1444 定理C の最後の CONJECTURE セルを閉鎖し、
   K1441 max_u(4) bookkeeping 全セル PROVEN 完成)。
6. **対照定理** [PROVEN (frame) + EXHAUSTIVE]: 奇素数 p では対角点は非共線 (Fano 公理) で
   u=4 設定が実在 (p=5: 46,500 組, p=7: 703,836 組の (4-arc, ℓ) 対)。u=4 不在は標数2現象。
7. **補足** [PROVEN・全称]: external chart ffff の matching 方程式は
   E1+E2 = (a+e)(b+d) (展開による char 2 恒等式)。

## 事前登録表 (宣言前に実行済み・開示)

K1443/K1444 と同じ事前実行開示の前例に従う。宣言時点で kit (probe 18 checks +
独立 verifier 13 checks) は 2 走 byte 同一で完了済み。予測値:

| # | 項目 | 予測 (=実測) |
|---|---|---|
| 1 | char2 q=4..256 ランダム 4-arc 対角点 | 共線 100%・非零 100% |
| 2 | ランダム arc+line (q=8..128) | held∈{0,1,3}・u=6−held 完全一致 |
| 3 | external 全 c q=8,16 + 先頭 c q=32 | held2=0・u4=0 |
| 4 | external case spectra | ffff{0,1}・Ifff{0,1}・Nfff{0,1,3}・INff{0,1,3} |
| 5 | u=3 ⟺ δ(S)=ℓ∞ | 不一致 0 |
| 6 | λ-ラベル ≡ 対角点判定 (q=8,16 全 c) | 不一致 0 |
| 7 | count3 (h 奇数) | q=8 全 c 3、q=32 先頭 c 11=(q+1)/3、q=16 全 c 0 |
| 8 | 奇 p=3,5,7,11 | 対角点非共線 100%・held=2 実在 |
| 9 | 定理E witness {P(0),P(c),INF,N} | h=2,4,6,8,10 (q=4..1024) で held=1 |
| 10 | tangent chart held∈{0,3}・secant∈{0,1,3} (q=8..64) | 再導出で一致 |

## 検証計画

- kit: research/experiments/ag2q-char2-diagonal-line-u4-absence-20261130/
  (probe_k1445.js・verify_k1445.py・PROOF.md・out/*.json・MANIFEST.md・fresh_run.sh)
- 独立検証器は carry-less 乗算 GF + Fermat 逆元で probe (exp/log 表 GF) と実装独立。
- 完了 log で fetch-back byte 照合 + 宣言との偏差ゼロを確認する。

## スコープ

PG(2,q) 標数2 の全称定理 (全素数冪・全 4-arc)。標準 11×11 空盤・19 roots・
二石root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・
verdict 不消費 (有限幾何 bookkeeping のみ)。
