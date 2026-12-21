# 2026-12-09 s11高速レーン: (3,3,m) F成分ペル計数のランプ分解（K1937）

セッション: _s11h 第07:0xZ（K1936 Addendum 1 出版後に継続）。
対象: yuubinnkyoku/kyouen-researches main（直接push・branch/PRなし）。

## 実施内容

1. **zeroJ曲線の代数幾何（K1936 Addendum 1・前半）**: zeroj_geometry.js v2
   （λ-展開バグ修正・多項式Sylvester行列式への全面移行）が全検証OK:
   ℚ既約・非特異・種数3 → Faltings有限性（zeroJ例外mは有限集合・全称）・
   局所法不可（p≤500全素数可解+ℤ₂解）。commit b35e75f で出版
   （K item Addendum・zeroj_geometry.js/zeroj_modp.js・両log・README・
   MANIFEST・session log の8ファイル・fetch-back 8/8 byte-exact）。
2. **ペル計数のランプ分解（K1937・後半）**: K1936 の F(m) に残った唯一の
   非明示部分（ペル計数 N_C/N_D/N_F）を閉じた:
   - 手計算で span の閉形式を導出（numC: span_k=x'_k (k≥1)・span_0=2・
     span_{−j}=x'_j / numD: span_k=u_{k+1}・span_{−j}=u_j / numF:
     span_k=w_k=2u'_k+4v'_k・span_{−j}=u'_j）。
   - 出版済み fmodel bigm 表（m=31..60）と手導出ランプ公式が完全一致
     （例: N_C(31)=2·29+4(26+12)=210・N_D(60)=4(58+53+34)=580・
     N_F(31)=2(29+13)+2·26=136）。
   - pell_ramp_33m.js で3重独立検証（グリッド直接/ペル軌道直接/閉形式ランプ・
     m=3..400違反0）+ 閉形式span主張のBigInt全点検査（|k|≤25・51点×3族）+
     軌道完備性（|y|≤10^5・36/38/22解すべて単一軌道所属）+ 出版値照合
     （m=31..60違反0）+ 漸近定数の数値確認。ALL_CHECKS_PASS。
   - 漸近法: N_C ~ N_D ~ (4/ln(2+√3))·m·ln m ≈ 3.0373·m·ln m・
     N_F ~ (4/ln(5+2√6))·m·ln m ≈ 1.7449·m·ln m・
     ペル寄与 4N_C+8N_D+8N_F = Θ(m log m)（sub-quadratic）。
     N_E=(5/4)m²+O(m) と合わせ F(m)=25m²+O(m log m)。
     ランプ公式のみで F(60)=102632 を完全再構成（較正）。
   - numF のランプ点は w_k < u'_{k+1} < w_{k+1} の厳密交互
     （2, 5, 18, 49, 178, 485, 1762, 4801, …）。

## 実装上の注意（再発防止）

- 閉形式span検査の初版は Number 浮動小数点で実装し、k≥16（span>2^53）で
  偽の不一致（精度劣化）が出た。BigInt 化で厳密一致を確認。大きなペル解を
  扱う際は span 計算も含めて BigInt 必須。
- w_4 = 17442（手計算メモの 17424 は誤り・スクリプトが正しい）。

## 出版

- K1937 item + 実験一式（scripts/pell_ramp_33m.js・output/pell_ramp_33m.log・
  README・MANIFEST-sha256）+ 本log。1コミットで main に直接 push。
- K番号は push 直前に不存在確認（並走レーンとの衝突時は main 優先で再採番）。

## 制約・備考

- check.py/build.py は未実行（リポジトリチェックアウトなし・パソコン到達不可）。
- 定理の全称部分（ペル軌道構造・符号解析・漸近法）は紙証明で完結。
  機械較正の範囲は有限（m≤400・|k|≤25・|y|≤10^5）だが、証明のギャップではない。
