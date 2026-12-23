# 2026-12-22 64 体タワー / gcd 構造の統合監査と未解決問題 (新ゴール round 59)

前ラウンド: `research/log/2026-12-22-cubic-gcd-map-monoid.md` (K3007)。
K3003–K3007 の 24 型構造を 1 本の監査スクリプトで横断検査し、未解決問題を整理した。

## やったこと

- **`tower_audit.py`** (新規): core JSON 6 個 (checks 57 個) と独立検証 JSON 6 個の
  全 agree を確認; class map から blocks/n27/aut を再計算し、refinement・invariants・
  tower 64 行と突合。checks 16 個 all True → output/tower_audit.json。
- **K3008** (kind question, status open): 統合監査の結果 + 未解決問題 Q1–Q5。
- `__pycache__` (1.25 MB) を削除。ディスク 7.996 GB 空き。
- 独立検証は既存の 6 つの verify-* JSON を再利用 (今回の新規 subagent なし)。

## 監査の結果

- core checks 57 個 all True; verify 6 JSON all agree:
  aut 60, periodicity 7 claims, missing 5 fields, refinement 49, invariants 36, monoid 28。
- 再計算: 24 gcd 型の blocks/n27/aut が refinement・invariants・tower 64 行と全一致。
- 集計: 64+5=69 体; 24 型 (d=1..64 で 19); 11 groups + 8 singleton; covers 46;
  idempotents 8; gens 2,3,5。

## 未解決問題 (Q1–Q5)

1. 他の 35 クラスの Aut (66880 のみ全 d 確定)。
2. bounds 改善 (d=90: 4..20; d=120/180/360: 2..18; F63: 11..30; F60: 3..18 等)。
3. twist / descent。
4. d>64 の非同型類 (5 型の実現は class map のみ)。
5. gcd(d, exp) 依存性の W(E6) 以外への一般化。

## 検証

- ゲート AUDIT/* 2 個、テスト TowerAuditTests 2 個、全ゲート再実行。
- 既存 verify-* 6 個の agree を監査で再確認。

## ファイル

- 新規: `tower_audit.py`, `output/tower_audit.json`, `output/tower_audit.log`
- 更新: `run.py`, `test_sixer.py`, `output/model.json`
- 知識: `K3008`
