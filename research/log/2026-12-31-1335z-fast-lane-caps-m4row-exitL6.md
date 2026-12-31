# 2026-12-31 1335Z fast lane: K8300 出版 — caps m=4 行 L(6)=(6,1) 退出回廊 3v−13 ≤ e(v) ≤ 3v (初の非多項式則退出、定理EXITL6-C)

- レーン: fast lane (1100z セッション継続)。宣言 4c47c676 (13:30Z、K8300) の出版フェーズ。
- 前状態: HEAD 4c47c676 (自宣言)。並走新コミットなし (出版前に list_commits 再確認)。

## やったこと

1. 検証器 verify_exitL6_corridor.py (556行、標準ライブラリのみ・fail-closed) 実行:
   **ALL GATES PASS、53,027 チェック・0 失敗・1.9秒** (G1 1,344 / G2 1,070 / G3 21,175 / G4 20,392 / G5 3,146 / G6 5,900)。
2. 出版6ファイルを main へ直接反映 (本コミット):
   - research/experiments/caps-m4row-exitL6-20261231/README.md
   - research/experiments/caps-m4row-exitL6-20261231/scripts/verify_exitL6_corridor.py
   - research/experiments/caps-m4row-exitL6-20261231/output/exitL6_verification.json
   - research/experiments/caps-m4row-exitL6-20261231/MANIFEST.sha256
   - research/knowledge/items/K8300-caps-m4-exitl6-corridor.md (kind: proposition, status: proved)
   - 本ログ。

## 定理EXITL6-C (全称、手証明 + 機械対照)

L(6)=(6,1)、N = t(w−1)、v := w−2:
- (i) V(t,v) ≤ 0 ∀t ≥ 3v+1, v ≥ 2 — 8層負カスケード (E_k(v) = ΔᵏNumL6(3v+1,v) < 0, k=0..7, ∀v ≥ 2, nb ≤ 356) + 符号移転鎖 C(N−6,t−1) > 17D* (組立ステップ H(t) ≥ 0 for t ≥ 25、基底3分類)。
- (ii) V(3v−13,v) ≥ 17 ∀v ≥ 6 — 9次端点多項式 P(v) ≥ 0 (先頭 +93798、nb=24991)。
- (iii) **3v−13 ≤ e(v) ≤ 3v ∀v ≥ 6**、両端タイト (e(2)=6=3v、e(200)=587=3v−13 厳密)。

核心: 生閉形式は初の3基底レベル形状 (N−1/N−4/N−6) で各レベルの主釣り合い O(v⁵) が 2−1−1=0 で厳密相殺 → **m=4 家族初の非多項式則退出**。K8296〜K8298 主釣り合いルールの適用範囲が構造的に確定。

観察grade (定理外): δ(v) = 3v−e(v) ∈ [0,13] for v ≤ 1000 厳密、δ=13 at {200,500,1000} (安定化候補・未証明)、δ ヒストグラム v=2..200 で 13 が支配的 (79/199)。below-set 単一区間 [4,e(v)] は v ≤ 60 (finite grade)。

## 運用メモ

- 宣言→検証器→出版の publish-then-execute フローは K8299 と同様に完了。
- 次候補: L(7)=(7,1) 退出 (同アーキテクチャ、NumL7 回廊)、K8287 残課題①候補集合十分性 (d=2 側部品が揃った、宣言推奨)、δ=13 安定化の全称証明、below-set 単一区間の全称化 (NumL6 単峰性、5層正カスケード)。
- check.py / build.py は PC 到達不能のため未実行 (標準開示)。
