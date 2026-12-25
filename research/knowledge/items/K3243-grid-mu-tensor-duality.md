---
id: K3243
title: "μ側とテンソル側の構造双対辞書と数値双対の否定（k=2フル符号の閉形式deg lcm(x^m+1,x^n+1) = m+n−gcd(m,n) vs D = mn/gcd²が独立関数であることを明示的反例対で証明）+ K3239カーネルモジュール分類の独立再証明（精確付値正規形v_φ(W_r) = m−u_rとargmax座標射影の単射性という別ルート・3行証明・単位不依存性も再確認）+ 新系C1: ord(τ|_K) | lcm_{r<s} gcd(n_r,n_s)（長さのみに依存する位数境界・ann(K) | lcm gcd(cof) | x^G+1の素朴な連鎖で証明・census 1900/3728でtight）+ 半単純性判定C2（K3239系2の即係・どのφも2因子以上がv_φ ≥ 2を持たない）。K3239 open「gcd>1でのテンソル積側との対応」・K3241/K3242 open「Dとdim im μの双対的関係」を解決（構造辞書+数値読みの明示的否定）。3728ケース独立検証 ALL PASS・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, invariant-factors, duality, tensor-product, diagonal-map, non-coprime, gcd, lcm, annihilator, tau-action, order-bound, semisimple, collapse-boundary, any-parity, k-factor, negative-result, independent-verification
aliases: [mu tensor structural dictionary, no numeric duality between D and deg lcm cofactor, same quantity u r phi on both sides, essential factor acts vs argmax dropped, order divides lcm of pairwise gcds, second-max semisimplicity, independent reproof of kernel module classification, exact valuation normal form, argmax coordinate projection injective]
relations:
  - type: resolves-open
    target: K3241
    note: "K3241 open_questions「D（対角部分群位数）とμ側dim im μ = deg lcm(cof_r)（K3238）の双対的関係」を解決。答えは二層: (i) 数値双対は存在しない（負の結果・証明つき）: k=2フル符号では両辺が初等閉形式 deg lcm(x^m+1,x^n+1) = m+n−gcd(m,n)（gcd(x^m+1,x^n+1) = x^{gcd}+1とlcm·gcd = productから）とD = lcm(m,n)/gcd(m,n) = mn/gcd²になり、(3,3)→(1,3) vs (2,2)→(1,2)（同D・異degL）・(3,5)→(15,7) vs (7,7)→(1,7)（同degL・異D）で独立関数。(ii) 真の双対は構造的: 両側が同一のper因子量u_r(φ) = 2^{b_r}−v_φ(g_r)（テンソル側ではK3241 T10のper特徴標量そのもの）で支配され、フラグは両側min(u,j)型計数公式で、極値因子の役割が正反対（テンソル側: 本質的因子=Jordanレベルで作用する唯一・他はスカラー化、μ側: argmax=カーネルから脱落する唯一）。K3242 open_questions[0]も同一のopenなので同時に解決"
  - type: extends
    target: K3239
    note: "K3239のカーネルモジュール分類（不変因子=付値多重集合から最大1個を除いたもの・unit非依存）を独立に再証明（本セッションはK3239出版前に独立導出し、出版前の最新main再取得でK3239の優先権を発見・分類自体は新規主張しない）。本キットの別ルート: per-φ正規形でμ_φ(c) = Σc_r W_r・v_φ(W_r) = m−u_rが精確（CRT冪等元s_φの付値0が鍵）→ argmax座標を殺す射影の単射性（DVR付値計算: v(c_{r*}) ≥ u_{r*} ⟺ c_{r*} = 0）→ 次元一致（K3238 T2のper-φ形）で同型。帰納法も変数変換も不要。加えてK3239にない2系: C1 ord(τ|_K) | lcm_{r<s}gcd(n_r,n_s)（K3239系3のlcm_φ ord(x mod φ^{u_φ})とは別の、長さのみの境界）とC2半単純性判定（どのφも2因子以上がv_φ(cof) ≥ 2を持たない ⟺ τ半単純）"
  - type: related
    target: K3242
    note: "辞書のテンソル側の項目: 組成多重度2^B−∏u_r(π_r)（K3241 T10）・JordanフラグK_j(χ) = a_j·P−max(0,a_j−v*)·Q（K3242 TC）・本質的因子のスカラー化（K3242 L2）・半単純性判定（K3242 TA'）と、μ側の項目: 組成因子数Σu−maxu・フラグdim ker(φ(τ)^j|K) = degφ·Σ_{r≠r*}min(u_r,j)（K3239）・argmax脱落・C2半単純性を対にして構造双対辞書を構成。辞書は両側の既証明公式の整列であり関手的同値などの更深い主張はしない"
  - type: related
    target: K3238
    note: "μ側の基盤（im μ = ideal((x^N+1)/L)・dim K = Σdeg cof−deg L・k=2巡回・同一因子）はすべて回帰として再検証（2384 k=2 ann=gcd(cof)・69同一因子ann=cof・3728次元3-way）。C1の証明にはgcd(x^m+1,x^n+1) = x^{gcd(m,n)}+1とlcm(x^a+1,x^b+1) = x^{lcm(a,b)}+1（char 2・lcm·gcd = product）を使用"
artifacts:
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/scripts/grid_mu_kernel_module_verify.py
    role: verifier
    note: "K3239の検証器grid_gcd_kernel_module_verify.pyとコードを共有しない独立検証器。3728コードケース（221長さタプル・k=2..6・N≤256・全パリティ混在・gcd>1が2564・高次既約Φ9/Φ11/Φ13/Φ17/Φ19既約+Φ7/Φ15/Φ21/Φ31/Φ33分割）+6031 flag検証（全φ全j・階差で不変因子を完全決定）+3157 one-support検証+3728 ann/τid/巡回/半単純+2217 ord行列検証（約数最小性つき）+C1多項式側3728/3728 ALL PASS・stdlibのみ・決定的（再実行でJSON byte-identical・elapsed欄以外）・約0.3秒・exit 0。direct側は特徴標も付値も使わない生のF₂線形代数: モジュール座標でのspread行列消去でker μ基底・ブロック対角x乗法の制限行列T（追跡付き還元・基底ごと再構成検査）・φ(T)^j核次元・Hornerでann(T) = 0・行列累乗でT^ord = I"
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/outputs/grid_mu_kernel_module_verify.json
    role: data
    note: "決定的JSON: 集計stats+check_counter（flag 6031・1support 3157・ann 3728・ord_divisibility 3728・k2回帰2384・identical 69）+ヒストグラム（dimK・ann_deg・ord・tau_id・cyclic・semisimple・gcd_gt1・ord_tight 1900/3728）+221タプル別ロールアップ+worked examples 11件+failed_cases（0）"
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/README.md
    role: proof
    note: "完全証明: 帰属とスコープの明示（分類はK3239・再証明のみ）・Lemma A（per-φ正規形・v_φ(W_r) = m−u_r精確・s_φ付値0）・Lemma B（argmax座標射影の単射性・DVR付値計算）・Theorem M1再証明（単射+次元一致・3行）・C1（ann | lcm gcd(cof) | x^G+1・char 2のlcm恒等式）・C2・双対辞書表（同一量u_r(φ)・極値因子の正反対の役割・min(u,j)型フラグ）・負の結果（k=2フル符号閉形式と独立対の明示）・worked examples 11件・not-claimed明記（辞書は公式整列・censusは有限データ・ord=tightは未特徴づけ・K3239の残open（軌道構造・生成元・τ不変補空間）には不触・q点版未到達）"
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/outputs/grid_mu_kernel_module_verify.log
    role: data
    note: "クリーン実行のstdout（cases=3728 fail=0 flag_checks=6031 flag_1support=3157 ann_zero=3728 tau_id=3728 ord_matrix=2217・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-mu-tensor-duality-0700z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README（Lemma A/B・M1再証明・C1・C2・辞書・負の結果。核: CRT冪等元e_φ = s_φ·(x^N+1)/φ^mのs_φはφ付値0なのでW_r = s_φ(x^N+1)/φ^{u_r}のφ付値はm−u_rが精確、よってargmax座標c_{r*}W_{r*} ≡ 0 (mod φ^m) ⟺ v(c_{r*}) ≥ u_{r*} ⟺ c_{r*} = 0で射影が単射、次元一致で同型。C1: φ^{e_φ} | gcd(cof_{r1},cof_{r2}) | x^{gcd(n_{r1},n_{r2})}+1・異φは互いに素なのでann | lcm_{r<s}(x^{gcd}+1) = x^G+1）。機械検証: 3728ケース独立コードでALL PASS・決定的（byte-identical）・flag検証は不変因子を完全決定（#{w_i ≥ j} = F_j−F_{j−1}）。回帰: K3238 T2/T3/T5・K3239系2-5相当を全ケースで照合。手検証例: E_3×E_3→K ≅ F₂[x]/(x²+x+1)・(3,3,5)フル→(A/(x+1))²⊕A/(x²+x+1)非巡回・(2,4,8)フル→{2,4}脱落でann = (x+1)^4・ord 4・(6,10,15)フル→ann = (x+1)²(x²+x+1)Φ_5・ord 30 = lcm(2,3,5)がC1でtight"
open_questions: "ord(τ|_K) = G（lcm pairwise gcds）がtightになる条件の普遍特徴づけ（census 1900/3728・(6,10,15)型の pairwise gcd がペアごとに素なときtightになりやすいが未証明）・K3239の残open（K内部のτ軌道長分布・不変因子ごとの生成元の明示構成・τ不変補空間の存在条件）は本キットでは不触・辞書の関手的定式化（両側を結ぶ実際の函手があるか）・q点版・固定幅盤への応用（11×11枝刈りへの接続）"
date: 2026-12-25
session: 2026-12-25 0700z fastlane
---

# μ側とテンソル側の構造双対辞書・数値双対の否定・K3239の独立再証明・新系C1（ord境界）

## 帰属の明示（最重要）

**カーネルモジュール分類そのもの（不変因子=付値から最大1個を除いたもの・
unit非依存・ann=2番目最大・巡回判定・τ=id境界）はK3239（0445zセッション・
0515zアデンダム・05:07Z出版）の定理**であり、本セッションはそれを独立に
再導出した後、出版前の最新main再取得でK3239の優先権を発見した。よって
分類は新規主張せず「別ルートでの再証明+独立検証」として位置づける。
本項目の新規寄与は: (1) 独立再証明（精確付値正規形+argmax座標射影の
単射性・帰納法も変数変換も不要の3行証明）・(2) 新系C1・(3) 半単純性判定C2
（K3239系2の即係だが記録されていなかった）・(4) 双対辞書と数値双対の否定
（K3239/K3241/K3242がopenとして残していた「テンソル積側との対応」の解決）。

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

K3238設定（N = ∏n_r・cof_r = (x^{n_r}+1)/g_r・u_r = v_φ(cof_r)・
e_φ = 2番目に大きいu_r）で:

1. **再証明（K3239の分類）**: K ≅ ⊕_φ ⊕_{r≠r*(φ)} F_2[x]/(φ^{u_r})。
   本キットのルート: (a) per-φ正規形μ_φ(c) = Σ_r c_r W_r・
   **v_φ(W_r) = m−u_rが精確**（W_r = s_φ·(x^N+1)/φ^{u_r}・
   CRT冪等元のs_φはv_φ = 0）。(b) argmax座標を殺す射影の単射性
   （c_{r*}W_{r*} ≡ 0 mod φ^m ⟺ v(c_{r*}) ≥ u_{r*} ⟺ c_{r*} = 0・DVR付値計算）。
   (c) 次元一致（K3238 T2のper-φ形）で同型。単位部分は付値計算に
   現れないのでunit非依存性もこの経路から再確認。
2. **C1（新系）**: **ord(τ|_K) | G := lcm_{r<s} gcd(n_r,n_s)**。
   証明: ann(K) = ∏_φ φ^{e_φ}。e_φ > 0なら上位2因子r1≠r2があり
   φ^{e_φ} | gcd(cof_{r1},cof_{r2}) | x^{gcd(n_{r1},n_{r2})}+1。
   異φの因子は互いに素なので ann(K) | lcm_{r<s}(x^{gcd(n_r,n_s)}+1)
   = x^G+1（char 2でlcm(x^a+1,x^b+1) = x^{lcm(a,b)}+1）。
   Gは長さのみに依存（g_rに依存しない）点がK3239系3
   （ord = lcm_φ ord(x mod φ^{e_φ})）との違い。census 1900/3728でtight。
3. **C2（記録係）**: τ半単純 on K ⟺ ann(K)無平方 ⟺ 全φでe_φ ≤ 1
   ⟺ **どの既約φも「v_φ(cof_r) ≥ 2となる因子r」を2つ以上持たない**
   （u_r = 1の複数因子は可・ブロックサイズ1）。
4. **双対辞書（両側の既証明公式の整列）**: 両側は同一のper因子量
   u_r(φ) = 2^{b_r}−v_φ(g_r)（φ | x^{n_r}+1、それ以外0）で支配される
   （テンソル側ではこれがK3241 T10のper特徴標量2^{b_r}−v_{π_r}(g_r)）。

   | | テンソル側 (K3240-42) | μ側 (K3238/39+C1/C2) |
   |---|---|---|
   | 対象 | 商A/T | 部分加群K ⊆ ⊕C_r |
   | 作用 | X̄（対角輸送） | τ（ブロックシフト） |
   | 成分ごとの計数 | 2^B−∏u_r(π_r) per χ | Σu−maxu per φ |
   | フラグ | K_j(χ) = a_j·P−max(0,a_j−v*)·Q | dim ker(φ(τ)^j\|K) = degφ·Σ_{r≠r*}min(u_r,j) |
   | 極値因子 | 本質的r* = argmax b_r: Jordanレベルで作用する唯一（他はスカラー化・K3242 L2） | argmax u_r: カーネルから脱落する唯一（K3239 M1） |
   | フル符号 | ker ψ = ideal(x^D+1) | im μ = ideal((x^N+1)/L) |
   | 半単純性 | 本質的因子+多重度 ≤ 2^{t*}条件（K3242 TA'） | 第二最大e_φ ≤ 1（C2） |

   両理論とも「極値因子1個の抜き出し/保持」構造で役割が正反対、
   フラグは両側min(u,j)型計数公式。
5. **負の結果（数値双対の不存在・証明つき）**: Dとdeg lcm(cof_r)の間に
   関数関係は存在しない。k=2・g_r = 1では
   gcd(x^m+1,x^n+1) = x^{gcd(m,n)}+1（char 2でx^a+1 = x^a−1・
   gcd(x^a−1,x^b−1) = x^{gcd(a,b)}−1）とlcm·gcd = productから
   **deg lcm(x^m+1,x^n+1) = m+n−gcd(m,n)**・
   **D = lcm(m,n)/gcd(m,n) = mn/gcd(m,n)²**。
   これらは(m,n)の独立な関数: (3,3)→(D,degL) = (1,3)と(2,2)→(1,2)は
   同D・異degL・(3,5)→(15,7)と(7,7)→(1,7)は同degL・異D。
   よって「双対」の真の内容は上の構造辞書であり数値同一性ではない。

## 検証 (computed・有限・独立コード)

3728ケース（221長さタプル・k=2..6・N≤256・全パリティ・gcd>1が2564・
高次既約Φ9/Φ11/Φ13/Φ17/Φ19（既約ファストパス: Φ_dが既約 ⟺
euler_phi(d) = ord_d(2)）+Φ7/Φ15/Φ21/Φ31/Φ33（分割））でALL PASS・
約0.3秒・決定的（byte-identical）。検証内容: flag 6031（全φ全j・
階差#{w_i ≥ j} = F_j−F_{j−1}で不変因子を完全決定）・one-support 3157・
ann(T) = 0が3728・ord行列検証2217（約数最小性つき）・C1多項式側
3728/3728・τ=id/巡回/半単紉の三方向一致3728ずつ・回帰
（k=2 ann = gcd(cof) 2384・同一因子ann = cof 69・次元3-way 3728・
τ安定性再構成5578基底ベクトル）。direct側は特徴標・付値を使わない
生のF₂線形代数で、K3239の検証器（order spectrumから復元）とは
独立なコード。

## エピステミック状態

- 分類M1と系2-5はK3239の定理（本キットは独立再証明・再検証のみ）。
- C1は新規（証明つき）。C2はK3239系2の即係（辞書のために記録）。
- 辞書は両側の既証明公式の整列であり、関手的同値などの更深い
  主張はしない。負の結果は証明済み（閉形式+独立対の明示）。
- census（ヒストグラム・ord_tight 1900/3728）は有限データ。
  ord = Gのtight条件は未特徴づけ（openへ）。
- K3239の残open（K内部の軌道構造・生成元の明示構成・τ不変補空間）
  には不触。11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py
  未実施（repo checkoutなし・慣例開示）。
- K番号は仮番号扱い（AGENTS.md規約）。
