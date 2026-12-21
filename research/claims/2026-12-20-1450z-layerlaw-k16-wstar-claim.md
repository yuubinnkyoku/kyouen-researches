# 2026-12-20 1450z claim: 層法則の k≥16 延長 + w* 根の k 依存・漸近 + companion 特徴付け (fast lane s11)

## Status: CLOSED (2026-12-20 1520z)

K2734 (companion-crossing・1350z クローズ済み) の次課題 3 点を着手した:

1. **層法則の k=16..22 延長** — 完了。1350z kit の inv3.js を未変更で
   INV3_KS=16..22 として再実行。K2731 機構は不変・検出 16 層すべて
   companionOk/rootShared/eqAtRoot true・companion は k 普遍 (3/3)。
   絶滅方程式の層は k≥16 で 0 個。spot サンプリングが薄い層を
   取りこぼすことを特定し k=16 ep− 内部 spot probe で層人口を確認
   (境界専属 4 部分集合・区間 [0, 0.0267] が閉形式 0.026950 と一致)。
2. **w* 根の k 依存・漸近挙動** — 完了。6 方程式の二次漸近展開
   (厳密有理 A/B/C・残差 t⁻³ 減衰を機械検証)・生存判定基準
   (A の零点が閉窓内にあること)・生存 3 方程式の閉形式
   w*(eq1) = π/(2t−π)・1−w*(eq4) = π/(2t−π)・1−w*(eq5) = 5π/(2t−π)・
   極限 π/2・π/2・5π/2・絶滅しきい値 k* = 8.510508 / 12.120719 /
   12.620719・全整数 k=8..2560 生存検証。旧 wstar v2 の ep+ η に
   偽定数項 (2−d) があるバグを発見・修正 (B: eq4/eq5 −2→0・
   eq6 2−0.5w→−0.5w)。根軌跡と K2734 xcheck (32/32) は不変。
3. **companion 形式の特徴付け** — 部分的回答。生存判定基準が必要条件
   (端点零点の companion 3 種のみ生存)。rung 構造からの候補導出は次課題。

成果物: research/experiments/layerlaw-ext-1450z-20261220/ (kit)・
research/knowledge/items/K2737-layerlaw-ext-series-law.md・
research/log/2026-12-20-layerlaw-ext-1450z.md。

## 実行形態 (開示)

layerlaw.js / inv3.js / model.js (1350z kit) を再利用・adapt。BigInt・厳密
trig で計算。決定性は 2 回実行 byte 一致。check.py/build.py は repo
checkout なしのため未実施 (慣例開示)。

## Notes

- 並走: 1355z s42-prescan (k=22) セッションは本スコープと無関係。
  n11 長期レーン (9330/11905 resume) も無関係 (push 競合時は再試行)。
- K 番号: 当初 K2735 として出版したが、14:51Z 出版の K2735-s42-prescan
  が K2735 を先取していたため、AGENTS.md 再採番ルールにより K2737 へ
  再採番した (2026-12-20 1548Z・fast lane s11 セッション・item ファイル
  も K2737-layerlaw-ext-series-law.md へ移動)。
- 本 claim を見た並走セッションは同一スコープを重複着手しないこと。
