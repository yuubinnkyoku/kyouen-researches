# 2026-12-03 w100: f=2 out-of-sample k=29..36 + QR-fiber 規準 (定理 Q) + 死ぬパターンの構造 (命題 R・予想 L) (高速レーン)

- 着手時 HEAD = `3d960d91` (w99b・最新 main)。K1575/w99b の次候補「f=2 表 k=29..36 延長」「fiber 規準の予言可能形」に着手。
  K1576/K1577 は着手時点で空き (git trees API で確認・push 直前に再確認)。
- **主成果 1・定理 Q (QR-fiber 規準・証明つき)**: collapse_f2(k) = #{f=1 パターン P : fiber(P) ∩ QR(M) ≠ ∅}
  (M = L / 2L・QR = (Z/M)* の平方元)。定理 F から 3 行で従う。**f=1 表があれば f=2 崩壊数は素数掃引なしで予言できる**
  (w99 の cube-fiber (f=3) と同じ形で、一般系 G: collapse_f = 繊維が f 乗像と交わるパターン数、で統一)。
  機械検証 k=4..36 両側 66/66。f=3 cube-fiber も本レーンの独立実装で再検証 66/66 (K1575 cube_fiber.js との収束)。
- **主成果 2・f=2 崩壊・周期表 k=29..36 (新規)**: NPGL raw 18/5481・8/1015・8/4495・12/2480・12/5456・18/2992・16/6545・16/5355・
  GSPLIT 18/5481・8/1015・8/4495・16/4960・16/10912・24/5984・16/6545・16/5355 (over-L = over-2L 33/33)。
  k=36 行は完全新規 (f=1 行 64/21420・128/42840 の F1PUB クロスチェック込み・33/33)。k=29..35 は並走 w99 の f=2 列と
  node-exact 収束 (7/7・独立実行再現)。**k=29 は f=2 でも merge** (raw 18 → merged 12・両側 6 対・k=5/13/17 家族の延長)。
  k=30..36 は f=2 merge なし。定理 F の f=2 恒等式 33/33。
- **主成果 3・多項式レベル検証 (symbolicX2・k=29..36)**: 全互素類の Burnside 項構成から f=1/f=2 類多項式を直接導出
  (fit 不使用・Theorem P 違反 0)。f-普遍性 230/230 (係数比較)・engine 4676 評価 0 失敗 (q=p²・p<2000)・
  symbolic-vs-fit 230/230 (Lagrange fit・次数 k−3・k=33 GSPLIT の稀パターン 111111111000 のみ PMAXFIT 600000 で解決)・
  単射性 (予想外等式 0)・merge expected=observed・broken 0。
- **主成果 4・死ぬパターンの構造 (K1577)**: 命題 R (dead-forcing 符号規則・証明つき十分条件: ns-on 座標 d が
  4|d [GSPLIT は d 偶数] か p≡3 (mod 4) 素因子を持てば死) は alive 例外 0 で健全だが、**必要条件ではない**:
  2432 死のうち 1187 は starvation 死 (off-condition 合流で on-coset 内の平方元が全滅・最小例 k=4 NPGL pattern 010・繊維 {5})。
  **予想 L (素局所性)**: 全 2432 死が witness 素数 p | M (繊維全類が p 部分で非平方) を持つ (2432/2432・選択衝突死 0 件)。
  witness 分布: 2 単独 450・3 単独 341・{2,3} 246・5 単独 54・{2,5} 41・{3,5} 31・{2,3,5} 24。
  per-k 内訳で k=29 (ns 類 {29} のみ・29≡1 (mod 4) で forcing 不可) の 30/54 死は全 starvation・全 witnessed、
  k=36 NPGL の 48 死は全 forcing (ns 類が 3≡3 (mod 4) を含む)。
- 実装バグ 1 件 (本レーン内で発見・修正): GSPLIT の 2-part dead-forcing を「任意の ns-on (2d≥4 で r≡3 mod 4)」と
  誤実装 → d 奇数では v₂(2d)=1 で r mod 4 は自由 (alive-but-forcing が大量発生して発覚)。
  正しくは「d 偶数 (4|2d)」。規則の証明と実装の照合で機械検証が即座に捕捉 (w98 lesson「規約を先に確定すると
  バグが機械検証で即座に見える」の再演)。
- 出版: 実験 `research/experiments/w100-f2-outofsample-k2936-20261203/` (w100.js・README.md・proof.md・outputs 8 files) +
  K1576 (f=2 表 + 定理 Q・proved) + K1577 (命題 R + 予想 L・conjectured) + 本 log。
  patterns2/qrfiber は再実行で byte-exact 一致 (決定性・sha256 比較)。
- 次候補: 予想 L の全称証明 (off-condition 合流の選択衝突死の不存在証明)・starvation 死の構造化
  (どの off-condition 合流が致命的か)・d 次元版・r 人対戦版への定理 Q/G 移植・単射性の一般証明 (k=4..36 は
  symbolicX/symbolicX2 で完全列挙検証済み)。
- 開示: 11×11 は全時点 UNKNOWN・verdict 不消費・check.py/build.py は sandbox に repo 全体がなく未実行 (慣例)・
  本成果は PGL(2,q) 軌道理論の理論面で 11×11 の盤面探索には直接効かない。
