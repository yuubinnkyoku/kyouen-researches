# c3-indep-reproof-0040z-20261219 — 定理 C3（k=3 failure ⟺ t ∈ (α, β)）の独立再証明（機械証明）+ 0110z 証明との完全相互検証

2026-12-19 高速レーン 0040z セッション（K2645 レジューム①「C3 の機械証明」）。
本 kit の本体証明（k3prove.py・7 リージョン 62 セル）の実行中に並走 0110z
セッションが同一定理（定理 C3・K2646・kit c3-proof-0110z）を先に出版した。
ため、本 kit は **同一定理の独立実装による再証明 + 相互検証** として出版する。

## ハイライト

1. **独立再証明（全称・機械証明）**: 0110z とは独立なアーキテクチャ
   （領域別メニュー + 順序/クリーク/ギャップ原子、プール 7/8/14、
   7 リージョン 62 セル・各セルで 2002 brute・クリーク検査・exhibit・gap 符号、
   すべて分数厳密）で同じ結論に到達: failure ⟺ t ∈ (α, β)、
   R2 で W = D = 2x₃、R3 で W = D = 2x₂、complement で gap > 0 かつ
   W/D は 7 リージョン閉形式メニューの値。有理 t > 1 で無例外。
2. **相互検証（k3cross.py）**: 2 証明の完全一致を認証:
   - X1: 0110z の 14 区分多項式主張 vs 本 kit の純整数 brute（56 有理サンプル）→ 全一致
   - X2: 0110z の 13 境界多項式はすべて本 kit の原子（定数倍一致）・各 zone に根 1 本
   - X3: 本 kit の 62 セルの W/D は 0110z 区分主張と全一致（62 セルは 14 区分の認証済み細分）
3. **整数経路の独立検証（k3check.py）**:
   - partA: 185 クラス実現単位（p ≤ 400・u ∈ {1,3,7,11,19}）で T3a 整数配置と
     t 多項式パラメータ化の要素ごと一致 + brute W/D メニュー一致 + failure ⟺ R2/R3
   - partB: 62 セルの値・勝者名・gap を純整数 brute で再検証
   - partC: Farey b ≤ 64・t ∈ (1, 30] の 36,511 点、全 OK
4. **勝者マップ**: 62 セルの W/D 勝者交代を全記録（winner_map.txt）。
   決定性: 2 回実行で cells jsonl バイト一致。

## 内容物

- `proof.md` — 主張・位置づけ・証明アーキテクチャ・リージョン表・相互検証・限界
- `scripts/k3prove.py` — 本体証明器（Sturm セル完全列挙・7 リージョン 62 セル）
- `scripts/k3cross.py` — 0110z 証明との相互検証（X1/X2/X3）
- `scripts/k3check.py` — 純整数独立検証器（partA 実現点キャリブレーション・partB セル再検証・partC Farey）
- `scripts/k3pos.py` — 系: (★)・(P3) の k=3 全称化の認証（62 セル・pos 完全地図・K2647）
- `scripts/k3probe.py` — 仮説スキャン（前提探索の記録）
- `scripts/k3menu.py` — 稠密メニュー発見スキャン（前提探索の記録）
- `scripts/poly.py` — 分数係数多項式機械（既存・無変更）
- `outputs/log_R1..R7.txt` — リージョン別証明ログ
- `outputs/cells_R1..R7.jsonl` — セルごとのサンプル点・W/D・gap・勝者
- `outputs/winner_map.txt` — 勝者交代の t 順序列
- `outputs/check_log.txt` — k3check ログ（partA/B/C 全 PASS）
- `outputs/cross_log.txt` — k3cross ログ（X1/X2/X3 全 PASS）
- `outputs/pos_log.txt` — (★)・(P3) 全称化ログ（max pos = 2・pos 地図）
- `MANIFEST-sha256` — 全ファイル SHA-256

## 関連

- K2646（定理 C3 の正本・0110z kit）: 本 kit は独立再証明・相互検証の証拠
- K2645（定理 T3a・予想 C3 の提示）: 前提
- K2644（定理 F・k=2）: 対照（k=2 は非有界 t > 2+√5、k=3 は有界 (α,β)）
- K2647（(★)・(P3) の k=3 全称化・本 kit の 62 セル分解の系）
