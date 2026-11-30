---
date: 2026-11-30
item: K1457
title: 五角形像の conic 非内接定理 (正則 hyperoval 内) の全称証明
status: done
---

# 2026-11-30 K1457: pentagon image conic non-inscription (regular hyperoval, char 2)

## 経緯

- K1456 のレジューム候補 (c)「W の conic 非内接の全称証明」と (a)「mixed
  q=32 全件」を同時に閉鎖する定理として着手。
- 手計算で進めた消去の誤り 2 件 (mixed の u₄ 項の取り違え、par5 の
  残 2×2 系の転記) を機械再計算で訂正した後に証明が閉じた。
- 可解条件の多項式が char 2 の quintic/quartic 判別式
  Δ=∏_{i<j}(a_i+a_j) と**単項式集合として完全一致**することで
  「パラメータ衝突 ⟺ 共 conic」の iff が従来の EXHAUSTIVE 観察
  (K1456 §6, q≤32) から全称命題に昇格した。

## 結果

- 定理T (par5+N)・定理T' (mixed): いずれのクラスの非退化六角形も
  6 pentagon 共有点に非零二次形式は載らない (6×6 Veronese 正則)。
- 主定理・iff 版: conic が存在 ⟺ Δ=0 ⟺ パラメータ衝突。
- 系: H 内非退化六角形からの δ 塔は第1 6-arc 段でも停止しない
  (K1456 定理W + 本項 + K1455 定理D6c)。
- ボーナス (mixed): det Veronese = Δ₄²。GF(16) multiset 全件で
  恒等式として証明 (次数 12 < 16)。

## 検証

- probe_k1457.py: 21/21 PASS、約 18s、2走 byte 同一
  (out sha256 091f975b…)。記号層 S1-S10 (GF(2) 多変数厳密演算) +
  有限層 N1-N8 (q=8/16/32 全件、q=64 mixed 全件 635,376 + par5
  20,000 標本、衝突方向、計数)。
- verify_k1457.py: 8/8 ALL_OK、約 27s、2走 byte 同一
  (out sha256 c646f8f7…)。独立経路: 第2既約多項式・原始元 log/exp 表・
  RREF rank・multiset 全件による判別式恒等式証明・系行列式の数値再導出。
- 開発中のバグ 6 件 (単位元の取り違え、衝突タプル除外、行転写、LCG
  サンプラー等) は PROOF.md §5 に開示済み。

## 出版

- item: research/knowledge/items/K1457-pentagon-image-conic-noninscription.md
- 実験: research/experiments/ag2q-pentagon-conic-noninscription-20261130/
  (PROOF.md, probe_k1457.py, verify_k1457.py, out/*.json, fresh_run.sh,
  MANIFEST.md)
- K1456 item に昇格注記を追記 (§6 観察の全称証明化)。

## 残務 (次のレジューム候補)

- (a) LS/monomial hyperoval (K1453) 内での同定理 (閉形式が parabola
  モデル固有なので新規導出が必要)。
- (b) δ 塔の第2段以降 (H を離れた iterate) の非停止。
- (c) par5 の 6×6 Veronese 行列式 = Δ₅×(非定数対称因子) の因子同定。
- (d) 一般 6-arc の pentagon 非共線 (K1455 レジューム)。
- 11×11 空盤・19 roots・2石 root・3手目・S2・全 closure class は全時点
  UNKNOWN・verdict 不消費。
