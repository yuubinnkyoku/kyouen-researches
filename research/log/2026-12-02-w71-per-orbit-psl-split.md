# 2026-12-02 w71 — per-orbit PSL 分裂判定（K1543）

## やったこと

K1542 の次候補「k ≥ 5 の per-orbit 分裂判定（G_split 個数は解消済みで
どの類が割れるかが open）」に着手。実験 → 全称証明 → 検証の順で完結。

1. **手法**: 軌道分解を Burnside と独立に正準形直接計算で実装
   （順序付き三つ組を x→∞, y→0, z→1 に正規化し残り像の base-64 打ち込み最小値）。
   各軌道代表の stab を PGL 全要素で掃引し、分裂を stab 全要素の PSL 所属で決定。
2. **全称証明（proof.md）**: det-類準同型 χ': PGL → C₂ を軸に
   - 補題B: 奇数位数元は常に PSL（位数論法・一行）
   - 補題C: split/nonsplit 半単純元の所属 = 2n | q∓1（F_{q²} 生成元展開）
   - 補題D: 対合の二分法（split: q≡1 mod4 / nonsplit: q≡3 mod4）
   - 定理3 subfield 補題: f 偶で PGL(2,q₀) ⊆ PSL(2,q)（S₄ ⊂ A₆ 型）
   - 系1: 奇数 k では偶数位数 stab 元がすべて split 型に強制
   - 系2: k ≥ 5 の自明 stab 軌道は常に分裂
3. **検証**: q ∈ {4,5,7,8,9,11,13,16,17,19,23} × k ∈ {3..8} で
   63 検査 ALL OK（閉形式照合・per-orbit 軌道-安定化群・χ' 準同型検査・
   要素別法則・PSL-only BFS・生成元閉包）。

## 発見

- q=9 k=4 の char-3 S₄ 類軌道（stab 24）は分裂 — subfield 補題
  （9 = 3²・f 偶で PGL(2,3) ⊆ PSL(2,9)）が説明。q=9 k=5 の 2 軌道も
  両方分裂（stab C₄ と D₅）。
- q=7 k=4 equianharmonic（stab A₄）の分裂を per-orbit で確認 —
  K1538 P4 「常に分裂」の別証明（nonsplit 対合が q ≡ 3 mod 4 側を担う）。
- q=5 k=5 のアフィン直線軌道（stab F₂₀）、k=6 の P¹ 全体（stab PGL(2,5)）
  はいずれも非分裂。q ≡ 3 mod 4 の奇数 k（q=7 k=5 の S₃ など）は
  系1 どおり stab 奇数位数のみで分裂。

## 障害・引き継ぎ

- **計算実行環境の長時間障害**: q=25..49 脚の実行と生ログ保存の直前に
  sandbox が 1 時間以上利用不可になり、~/w71（作業 tree・出力）が
  保存・再取得不能に。出版は GitHub connector 経由（sandbox 非依存）で
  実施し、w71.js は w70.js の core を byte 取り込み + 追加部で再構成
  （サイズ照合 22,062 byte）。延長脚は README の 1 行ループで再現可能。
- lesson: ①GF(p^e) (e>1) で ⟨x+1, −1/x⟩ は素部分体の部分群にしかならない
  （q=9 で A₄・位数 12）— PSL 閉包には原始元の並進 x ↦ x+ω が要る
  ②正準形直接計算（三つ組正規化）は orbit walking より数桁速く、
  Burnside と完全に独立した軌道数の第3系として使える
  ③要素別法則（補題B–D）は stab 掃引にほぼ無料で乗り、
  誤った法則（2n | q−1 の剰余方向を逆に書く等）を即座に弾く陰性対照になる。
- 次候補: q=25..49 延長脚の再実行と outputs 出版・k-subset 安定化群型の
  発生分類の全称化（有限部分群分類との接続）・H 内 4 点族 part211 q=9
  残差分裂の説明・r 人対戦・d 次元版・Grundy・極大配置。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  closure class は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（計算環境障害・慣例的開示）。
