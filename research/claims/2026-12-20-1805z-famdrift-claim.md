# 2026-12-20 1805z claim: FAMDRIFT — 全条件付き family の根 drift atlas (fast lane s11)

## Status: OPEN → CLOSED

K2719 (COND-MIGRATION) の family ladder 予想機構 (「各 family の
cross 点群は k の増加とともに窓に対して上昇し、ep+ 窓 → ep− 窓 →
窓の上へ通過する」) を対象とする。事前主張:

**主張 1 (被覆)**: family 分類 (F_j = {+g_{2r}+f_{2k−4−2j}} (j=0..12)・
famC = {+g_{2k−2}+1}・famD = {+f_{2k−2}+1}・famB/F/G/H =
{−f4/6/8/10+g_{2r}}) は出版 corpus (k=7..25・23 を除く) の条件付き
179 形式を完全被覆し、famdrift の連続条件付き member との差分は
K2742 の GAP-ROOTED 10 形式に一致する (PUBLISHED-NOT-COMPUTED = 0)。

**主張 2 (寿命表)**: k=7..30 両窓で各 family の条件付き member の
出現 k 区間 (寿命表) が atlas の通り確定する。特に F_2 (famE) の
ep+ 寿命は k=13..19 で終了 (k=20..25 の不在は通過完了)・F_3
(famE2) の ep+ は 18..21 と 25..30 の 2 波 (k=22..24 は cohort 間の
空隙)・F_4/F_5 は ep+ 初参入 22/27。

**主張 3 (例外)**: famD の ep− 正規化位置は単調下降で k×normPos ≈ 3.2・
famC の ep+ 位置は緩慢上昇で、両者とも k=30 までに窓を抜けない。

**主張 4 (相互検証)**: k=23/26 で famdrift の計算集合は K2742 predictk
事前登録予測と完全一致する (差分 = PATTERN 4 形式)。

## 検証計画 (実行前)

1. famdrift.js を k=7..30 で実行し atlas を生成。
2. 出版 corpus 179 形式の被覆と差分を検査。
3. k=23/26 で predictk 出力と突合。
4. 決定性: 2 回実行で byte 一致。

## 結果 (実行後・2026-12-20 18:3xZ)

- 被覆: **179/179** (F_0 が k=7 ep− +g4+f10 を分類)。差分は
  **GAP-ROOTED 10 形式と完全一致** (PUBLISHED-NOT-COMPUTED = 0)。
- 寿命表: 主張 2 の通り確定 (atlas 参照)。F_2 ep+ 追跡 member
  +g8+f_{2k−8} の位置 0.025 (k=15) → 0.878 (k=19) で単調上昇・
  k=20 で ep+ 抜け・ep− 側で 0.027 (k=20) → 0.664 (k=30) で継続。
  F_3 は旧 cohort k=21 抜け (0.736) → 空隙 22..24 → 新追跡 member
  +g10+f_{2k−10} が k=25 に 0.058 で参入。
- 例外: famD 0.459 (k=7) → 0.105 (k=30) 単調下降 (k×normPos =
  3.21 → 3.15)・famC 0.027 (k=11) → 0.756 (k=30) 緩慢上昇。
  両者とも k=30 まで窓内。
- 相互検証: k=23/26 で famdrift ⊆ predictk で差分はちょうど
  PATTERN 4 形式 (ep− {+2f_{2k−2}, +f_{2k−2}+g_{2k−2}, +21}・
  ep+ {+2g_{2k−2}})。
- 決定性: famdrift-atlas sha256 168473c4… で 2 回 byte 一致。

## エピステミック状態

[COMPUTED] (k=7..30 有限計算・k=26..30 は s52+ 出版時に検証)。
K2719 通過機構の全称化と famD/famC 永久性は [CONJECTURED]。
11×11 空盤 UNKNOWN (不変)。
