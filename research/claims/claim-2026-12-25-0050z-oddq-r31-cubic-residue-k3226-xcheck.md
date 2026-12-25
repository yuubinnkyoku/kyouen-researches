# Claim: 2026-12-25 0050z — R31 立方剰余構造同定 (K3228・computed) + K3226 主張 3・4 (929・593) の thirdparty xcheck + K3227 補題 A の E 因子特殊化の独立交叉検証

## Status: CLOSE

## セッション

0050z fastlane。開始時に最新 main を確認したところ、同時刻の
並走 0050z セッションが K3227 (grid 積 gcd 閉形式 + テンソル積
補題・claim CLOSE 済み) を出版済みであり、本セッションが準備して
いた「E_m ⊠ R (一般 cyclic 因子) の定義集合公式」はその補題 A の
Z_1 = {0}, e_1 = 1 特殊化として含まれることが確定した。よって
同公式は単独の K 項目としては出版せず、以下の 3 主張に組み替えた。

- 主張 1 (K3228・新規): R31 の立方剰余構造 (K3227 の応用計算に
  現れない R31 単体の構造精密化)。
- 主張 2 (observed): K3227 補題 A の E 因子特殊化の独立導出と
  5 インスタンス交叉検証 (異なるコード経路: 文字評価 4 ケース
  分析 vs 多項式イデアル)。
- 主張 3 (observed): 0030z セッション (K3226・CLOSE) の主張 3
  (929) と主張 4 (593) の手法を変えた独立再検証 (thirdparty
  xcheck・verifies)。

n11 battery レーンのファイル群には非接触。

## 主張

1. **K3228 (computed)**: K_atom(929) の [31,10,10] 因子 R31
   (0030z 出版代表 {1,3,7,15}・抽出側乗法子同値代表 {1,5,11,15})
   について、H = ⟨27⟩ (立方剰余類・|H|=10・2,−1 ∈ H) とすると:
   (a) T_R({1,5,11,15}) = {0}∪H∪9H・非根 = 3H、
   (b) T_R({1,3,7,15}) = {0}∪H∪3H・非根 = 9H、非根は常に
   単一の立方 cyclotomic 類、(c) R31^⊥ = [31,21]・
   dim = (2p+1)/3 (p=31 ≡ 1 mod 3)、(d) 重量 10 語は 31 個で
   単一シフト軌道・交差スペクトル f(g) = {2:10, 3:10, 4:10} により
   **(31,10,3) 差集合ではない**、(e) 93 クラスの定義集合
   S = units(93) ∪ ({0}×T_R) = 81 元が出版 reps
   {0,1,5,7,9,11,15,17,21,23,33} の coset 和と集合一致。
2. **K3227 特殊化の交叉検証 (observed)**: E_m ⊠ R の定義集合公式
   S = {(a′,b′): a′≠0 ∧ b′≠0} ∪ {(0,b′): b′∈T_R}・
   dim = m+n−1−|T_R|・(0,0)∈S ⟺ 0∈T_R を、文字評価式
   ĉ(β^t) = Â(a′)·[b′=0] + [a′=0]·R̂(b′) (m,n 奇) の
   4 ケース分析から独立に導出し、5 インスタンス
   ((3,5,E5), (5,3,E3), (3,7,E7), (3,5,F_2^5) (T_R=∅・
   (0,0)∉S), (3,31,R31)) で全語列挙により検証
   (crt_product_lemma.py・ALL PASS・exit 0)。
   K3227 補題 A (出版済み) の特殊化に一致し、新規定理は主張しない。
3. **K3226 主張 3・4 の thirdparty xcheck (observed・verifies)**:
   - 929: 重量 30 語シグネチャ整列 → E_3⊠R 4096 語一致 →
     対交差パターンからのブロックシフト標識復元 + 点別解 →
     φ(R_K) = R_class (1024 語) → 93 ラベル全語一致 (4096 語)。
   - 593: クラス側対称化 triple 不変量でアンカーした軌道探索で
     33-cycle を復元 (0.3s) → 4096 語一致。
   - 入力 K_atom は 0030z 成果と独立に出版済み light_cprime.py
     (2240z kit) から再抽出 (抽出 W は 0030z 出版値と一致)。
   → K3226 主張 3・4 の verifies (K3226 自体の status は
   変更しない・claim は CLOSE 済み)。

## 検証

- kit A (oddq-r31-cubic-residue-embox-defset-0050z-20261225):
  crt_product_lemma.py・ALL PASS (exit 0)。主張 1 (a)-(e) と
  主張 2 の 5 インスタンス。
- kit B (oddq-newfam-isomorphism-0030z-20261225-thirdparty-xcheck-0050z-20261225):
  iso929_full.py・orbit_anchor.py (929 sanity)・orbit593.py、
  すべて exit 0・全語一致 True (主張 3)。
- 標準ライブラリのみ。11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## エピステミック状態

主張 1 は有限計算 (computed)。主張 2・3 は観察・交叉検証
(observed) で、主張 2 の全称命題自体は K3227 (proved・別
セッション) が担う。K 番号は仮番号扱い (AGENTS.md)。

## クローズ記録

push 後の fetch-back で全 19 ファイル (kit A 5・kit B 11・
K3228・claim・log) がローカルと byte-exact 一致
(コミット 777d8ff8 + 末尾改行修復 fed9f6ee)。両 kit の
MANIFEST-sha256 は repo 上のファイルに対して有効
(sha256sum -c 全 OK・スクリプト再実行 exit 0・出力
byte-exact 再現)。クローズ。
