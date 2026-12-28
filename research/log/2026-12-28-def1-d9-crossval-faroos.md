# 2026-12-28 DEF1-D9 クロスバリデーション・s=10 エッジ・far-OOS s<=37・V3''' 電池 (0330z fast lane)

0200z レーンの K3594 (DEF1-D9 法則) 出版と並行して本レーンが独立導出した
法則を、重複出版にせずアドエンダム4点に転換した。
kit: `research/experiments/def1-d9-crossval-faroos-0330z-20261228/`

## 1. クロスバリデーション

K3594 (parity 統合 mu2, s>=11) と本レーン導出 (sig 分割 mu2, s>=10) が
census s=11..30 全 28,490 族で点一致 (0 不一致)。OOS s=31..34 (37,644 族)
も両法則 bad=0 (oos_dual.js)。2定式化は構造的に等価。

## 2. s=10 エッジ層

K3594 の規則を s=10 で評価すると 6 族が engine と不一致
([5,3,2], [4,4,2], [4,3,3], [3,1^7], [2,2,2,2,1,1], [2,2,1^6])。
s=10 は K3594 のエンベロープ外なので同 item の誤りではない。
本レーン導出は s=10 を正しくカバー (census 28,532 bad=0, OOS 37,644 bad=0,
TAMPER 14/14, 独立 Python xcheck 28,532 bad=0)。
→ DEF1-D9 法則のエンベロープは s>=10 に拡張。

## 3. far-OOS s=35..37

単一プロセス OOM (s>=35) を gen_chunks.js (3000族/chunk) +
node --max-old-space-size=1400 worker で回避し、s=35 (14,883) /
s=36 (17,977) / s=37 (21,637) を両法則とも検査: 全 bad=0 (54,497 族 × 2)。
→ DEF1-D9 法則の検証エンベロープは s<=37 に拡張。

## 4. V3''/V3''' 電池 (DEF1-D10 縦還元の A子・B子 claim 化)

- V3'' (verify_v3dprime.js): def1d10 = mex{def1d9claim A子,
  engine B子 (DEF1-D8 点 H(s-2,X∖1,s-10)), 1^engine C子 (DEF2-D10 点)}
  が s=11..30 全 28,490 族で engine・K3593 def1d10claim 両方と 0 不一致。
  s=11 は z=0 で C子が存在しない構造を正しく処理。
- V3''' (verify_v3dprime2.js): B子点は s_B=s-1>=11 の DEF1-D8 点そのもの
  なので K3596 def1d8claim (sha256 1721c08d 照合済み) で claim 化。
  s=12..30 全 28,434 族 badEngine=0 badClaim=0。
→ 残る engine 依存は C子 (DEF2-D10 点 H(s-2,X,s-12)) のみ。
K3593・K3594・K3596 の3法則が単一 mex で整合。

## 検証

- census s=10..30: 28,532 bad=0 (check_census.js)
- crossval s=10..30: 法則間 0 不一致・s=10 エッジ 6 族の特定 (crossval.js, s10edge.js)
- OOS s=31..34: 37,644 bad=0 両法則 (oos_dual.js)
- far-OOS s=35..37: 54,497 bad=0 両法則 (dual_chunk_worker.js, chunk 実行)
- V3'' s=11..30: 28,490 badEngine=0 badClaim=0
- V3''' s=12..30: 28,434 badEngine=0 badClaim=0
- TAMPER 14/14 検出 (tamper_def1d9.js)
- 独立 Python xcheck (生再帰 Hraw): s=10..30 28,532 bad=0

## Status / NEXT

CLAIM, NOT a theorem。エンベロープ: 法則一致 s<=37 (s>=10)、
V3''' 電池 s<=30。NEXT: DEF2-D10 点 H(s-2,X,s-12) の法則化 (C子) →
DEF1-D10 縦還元の完全 claim-only 化。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS 判定は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
