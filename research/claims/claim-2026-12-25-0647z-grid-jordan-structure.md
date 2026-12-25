---
claim_id: claim-2026-12-25-0647z-grid-jordan-structure
session: 2026-12-25 0647z fastlane
status: CLOSED
created: 2026-12-25
items: [K3242]
---

# claim: 対角シフトXのA/T上Jordan構造の完全決定（K3241 open(a)(b)の解決・本質的因子の一意性とe(χ)閉形式・完全ブロック公式・半単純性判定の修正）

## 目標

K3241（0609z・対角輸送ψ⁻¹(T)の完全決定）がopen_questionsとして残した
(a)「偶数ケースのe_π閉形式」と(b)「XのA/T上のJordanブロックサイズ完全決定」
を全称定理として解決する。特にK3241が予想した上界 e_π ≤ 2^{v₂(D)} を証明し、
どのケースでtightになりどのケースでstrict belowになるかを完全に分離する。

## 主張（仮番号 K3242・全称・任意k≥2・任意gcd・任意パリティ）

K3241設定で n_r = 2^{b_r}·n'_r、B = Σb_r、t_r := v₂(c_r) = B − b_r:

1. **本質的因子の一意性（L1）**: rが本質的（t_r < b_r ⟺ 2b_r > B）なら
   それただ一人（b_r + b_s > Bは2つ同時に成立不能）。本質的因子は
   argmax b_r。
2. **非本質的因子のスカラー化（L2）**: t_s ≥ b_sなら全χ成分で
   (1+y_s)^{c_s} = 1。よってK3241 open(a)が想定した混合モノミール
   （z₁+z₂+…）場合が**空疎**。本質的r*存在時 X = λ(χ)·(1+y_{r*})^{c_{r*}}。
3. **e(χ)閉形式（TB）**: 本質的r*存在時、χ成分での最大Jordanブロックは
   e(χ) = 2^{b*−t*} = 2^{v₂(D)}（あるs≠r*でv_s > 0のとき）、
   または ⌈v*/2^{t*}⌉（v_s = 0 ∀s≠r*のとき、このときv* > 0）。
   e_π = max over bad χ with minpoly(λ(χ)) = π。常に e_π ≤ 2^{v₂(D)}。
4. **完全ブロック公式（TC）**: K_j(χ) = dim ker(N^j | M_χ/S_χ)
   = a_j·P − max(0, a_j−v*)·Q、a_j = min(j·2^{t*}, 2^{b*})、
   P = ∏_{s≠r*}2^{b_s}、Q = ∏_{s≠r*}(2^{b_s}−v_s)。
   dim ker(π(X)^j | A/T) = Σ_{χ bad, minpoly(λ(χ))=π} K_j(χ)
   （**deg π倍なし**: F_qスカラー拡大で次元保存・πの各根が自分のχを通る）。
5. **半単純性判定の修正（TA'）**: X半単純 ⟺ [本質的因子なし] または
   [本質的r*かつ g_s = 1 (∀s≠r*) かつ g_{r*}の全既約因数の多重度 ≤ 2^{t*}]。
   本質的因子だけでは非半単純を含意しない: (3,4),(1,x+1)は本質的
   （b* = 2 > B/2）なのに g_T = x³+1は無平方。
6. **ジャンプ判定（TD）**: deg g_T > deg rad(g_T) ⟺ 本質的因子が存在し
   かつ e(χ) ≥ 2のbad χが存在。

## 検証

- 1533コードケース（103長さタプル・k=2..5・N≤256・全パリティ混在）で
  direct側（特徴標を使わない独立線形代数: R→A/T核からのg_T・F₂上因数分解
  からのe_π・π(X)^j核次元からのJordan）と閉形式側の全照合がALL PASS。
  2559 e_π・2256 Jordan π（N≤128・全j = 1..e+1）・1533半単純/ジャンプ判定。
- 37機構スポット（非本質的自明性・Z = (1+y)^{c*}−1の単元正規形・
  mult-by-Zのランク = dim ideal(y^{2^{t*}})）。
- 3 worked example回帰: (2,4),(x+1,1)→(x+1)²、(2,16),(1,(x+1)^13)→(x+1)^7、
  (2,24),(x+1,1)→e=4（K3241 censusと一致）。
- 決定的: 再実行でJSON byte-identical（elapsed_seconds欄以外）。stdlibのみ・
  約5秒・exit 0。

## エピステミック開示

- 11×11空盤のUNKNOWN不変・verdictsの消費なし（本セッションは不使用）。
- repo checkoutなしのため check.py / build.py は未実施（慣例開示）。
- census（e_πヒストグラム等）は有限データであり全称主張ではない。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsに記録）。

## CLOSE (2026-12-25 0647z)

- 出版コミット 617d3613: kit 6ファイル + K3242 item + claim(OPEN) + log の単一コミット。
- fetch-back照合 9/9 byte-exact（raw text比較・全ファイル一致）。
- 検証キットは決定的: 1533ケース+2559 e_π+2256 Jordan π+37機構スポット+3回帰 ALL PASS、
  再実行でJSON byte-identical（elapsed_seconds欄以外）・stdlibのみ・exit 0。
- K3241 open(a)(b)解決をK3242 itemのrelationsに記録。census（e_πヒストグラム等）は有限データ。
- 修復記録: CLOSEコミット153953a5は誤った本文（ツール戻り値の抽出バグ）でclaimを上書きした。
  本コミットで本来のclaim全文+CLOSE節に復元しfetch-back照合で確認した。
