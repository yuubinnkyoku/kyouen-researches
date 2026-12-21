# s=10 ep+ q0 rank prescan (fast lane s11, 0610z, 2026-12-20)

s=10, ep>0 (Re(z^10) < 0 ⟺ φ ∈ (π/20, π/19), t = cot φ ∈ (cot(π/19), cot(π/20)) =
(5.99267…, 6.31375…)) の q0 rank prescan。s10epminus-prescan-0500z-20261220
(ep− 側) と同一の手法の対称分岐。box_q0 は K2685 定理 QG (s≥6, ep>0:
box_q0 = 2·Im(z^{s+2}) = 2·Im(z^12) = +f12+g12) により pin し、
全 spot で q0count > 0 (box_q0 が C(26,5)=65,780 集合の値として達成される) を確認。

## 主な結果 (BMAX=40)

1. **spots 155** (B≤40、ep+ 条件 Re(z^10)<0 と φ 窓の両方で厳密にフィルタ)。
   B≤20 では 41 spot。rank ∈ {23, 24} (23: 105 spot, 24: 50 spot)。
   distinctTotal = 67 (全 spot 不変)。unidentified = 0 (below 値はすべて
   2-原子線形形式で同定)。
2. **always 22 形式 + conditional 1 形式 (-f2+g8)**。-f2+g8 は rank-24 の
   全 50 spot で below-set に入り、rank-23 の spot では入らない
   (155/155 で整合・0 例外)。
3. **交差 23 本 (interior 15 + boundary 8)**。boundary 8 本はすべて
   t0 = cot(π/20) = 6.31375… (ep=0 境界・窓の右端) で発生。左端
   cot(π/19) (19φ=π 縮退) での交差は 0 本。交差集合と crossingPolys は
   B=20 と B=40 で完全一致 (交差は t の連続関数の符号反転で検出しており
   B 非依存)。
4. **rank 二分法の整合**: rank-24 spot の t 範囲 [6.21428…, 6.31250…] と
   rank-23 spot の t 範囲 [6.00000…, 6.21212…] は、後述の s10tstarp による
   box_q0 交差 p09 (-f2+g8 vs +f12+g12) の厳密 bracket
   (6.212146214305, 6.212146214306) の両側にちょうど分かれる
   (155/155、違反 0)。
5. **polySpotCheck 0 mismatches (96 ペア×spot 検査)**。ただし本 kit の
   PevalRat は固定スケール 2K=12 に修正済み (下記バグノート)。

## PevalRat スケールバグノート (本セッションで修正)

`P_h(t) = (1+t²)^6·h ∈ Z[t]` に対し `B^12·P_h(A/B) = N^6·h(A/B) ===
ゲーム整数差` が正しい恒等式。初版は `pdeg(P)` をスケールに使っており、
t^12 先頭項がキャンセルして deg P < 12 になるペア (ep+ では 23 本中 9 本)
で不整合なスケールを比較して 30 mismatches を出した。固定スケール化で
0 mismatches。**ep− 側の出版済み prescan (s10epminus-prescan-0500z) の
polySpotCheck にも同種の潜在バグがあるが、ep− の 14 交差 poly はすべて
deg ちょうど 12 なので無害** (当時の 0 mismatches は正しい)。s10tstarp
(s10epplus-tstar-0610z kit) の spot 突合は最初から固定スケール。

## 再現

```bash
node prescan10p.js 20   # ~5 s, 41 spots
node prescan10p.js 40   # ~9 s, 155 spots (outputs/s10epplus-prescan-b40.json と同一内容)
```

## ファイル

- `prescan10p.js` — prescan 本体 (spot 列挙・C(26,5) 全列挙 BigInt・
  2-原子形式同定 338 候補・交差 dense scan 4000 点 + float 二分 +
  整数多項式化 + pairwise gcd)。
- `model.js` — model_points / box5 / cipow (ep− kit と同一)。
- `outputs/s10epplus-prescan-b40.json` — BMAX=40 実行結果。
- `MANIFEST-sha256.txt` — sha256。

## 後続

- 交差 23 本の無理数性・窓内一意性・境界機構は s10epplus-tstar-0610z-20261220
  (s10tstarp.js) で [PROVED] 化 → K2696。
