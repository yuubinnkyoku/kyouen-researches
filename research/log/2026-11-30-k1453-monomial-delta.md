# 2026-11-30 K1453: 単項式超楕円 M_d の δ(S) — 閉形式・ミラー対称性・全数列挙 (高速レーン)

## 宣言 (事前登録、実行前に確定した目標)

K1452 の残務「LS/monomial hyperoval 拡張」: M_d = {(t^d, t, 1)} ∪ {INF, N} の
δ(S) 閉形式 (全カテゴリ)、対角線と S の非交差の一般化、d = 2^i 系のミラー構造、
そして q ≤ 128 の全数列挙による像統計の確定。

## 完了内容

- **定理A′** [PROVEN]: par4 δ = (Σ_w w^{2d}Π(rest), Σ_w w^{2d}Br1, Σ_w w^{2d}Br2)
  (Σ_w は4変数・rest は残り3変数、Π=(x+y)(x+z)(y+z)、Br1=Σx²(y^d+z^d)、
  Br2=Σx²(y^{d+1}+z^{d+1}))、par3+N δ ∝ (Σ_ord xy^{2d}, Σ_ord x^d y^{2d},
  Σ_ord x^{d+1}y^{2d})、par3+INF δ ∝ (Σ_ord xy², Σ_ord x²y^d, Σ_ord x²y^{d+1})、
  par2 δ ∝ (a+b, a^d+b^d, a^{d+1}+b^{d+1})。d=2 で K1452 定理A を正確に復元。
- **定理V′** [PROVEN]: char 2 で任意の 4-arc S について S∩δ(S)=∅ (円錐曲線
  仮定不要、K1452 補題V の鋭敏化)。3行証明。
- **定理B** [PROVEN]: ミラー直線変換 τ(x,y,z)=(y,x,z) により
  M_{2^i} = τ(M_{2^{h−i}}) が点集合として厳密に成立 (u=t^{2^i} 再パラメタ化)。
  系: i≡−1 mod h (d=2^{h−1}) では M_2 (正則) の全統計が INF↔N 付きで移転
  (d=64@q128: INFsec 各 82677=(q−1)(q−2)(q−4)/24 を機械確認)。
- **定理P2** [機械的全数列挙で確立]: 擬並進 (d=2^i, gcd(i,h)=1) の par2 δ は
  無順序対から external[h奇]/chord[h偶] 全体への全単射 (各直線ちょうど1)。
  (4,8),(5,4),(5,8),(7,4),(7,8),(7,16),(3,4) で完全列挙確認。
- **全数列挙** [EXHAUSTIVE]: q=32 (d=4,8: per-class 一様 10/40/30・Z0 1240;
  Segre d=6: 非一様・9値)、q=128 (d=4/8/16/32: ext=chord 各 644・INFsec 各 889
  [h=5 では INFsec 0 という h 依存]、d=64: 正則ミラー、Segre d=6: 非一様・
  per-line 10値・par3INF は全 16383 有限勾配直線へ全射)。全config で
  S_hit=0 (定理V′)、delta_zero=0、hyperoval validity True。
- 開放問題 7 件を PROOF.md §5 に登録 (Segre 非一様性の特徴付け、par3 像の
  h 依存閉形式、ext=chord 等価条件、INFsec 出現条件、Segre par2 非単射の
  ファイバー構造、par3INF 全射の一般性、一様計数 10/40/30・14/28・644・889
  の閉形式)。

## 検証

- probe_monomial_delta.py 88/88 PASS (記号エンジン S1–S3 + 数値 N1–N6)、2走 byte 同一。
- verify_monomial_delta.py (独立実装: 2番目既約多項式を探索で発見・ガウス消去による
  対角点・δ=X×Zp・Sarrus 行列式) 58/58 ALL_PASS、2走 byte 同一。
  GF(16)⁴ 全点評価 (par4 d=4,6: 次数 2d+2≤14<16 で厳密)、GF(32)³ (par3 d=4,6)、
  GF(64)³ (par3 d=8: 次数 32<63)、GF(32)²/GF(128)² (par2 d=4..32) による
  恒等式の独立全称検証。q=32 全カテゴリ・q=128 light/heavy (d=4,6,64) の独立再列挙。
- fresh_run.sh で再生成可能。sha256 は MANIFEST.md に記録。

## 偏差

ゼロ (宣言した目標をすべて完了。par4 d=8 の full-space 評価は GF(32)⁴ が必要な
ため未実施 — 記号エンジン証明+ミラー (定理B) で d=4 に帰着、PROOF.md §1 に明記)。
