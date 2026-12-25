---
id: K3248
title: "g側witness判定式GSIDE: 素数pのwitnessはp-topペア（min(v_p(n_r),v_p(n_s)) = v_p(G)）上でしか起こらず（TOPPAIR補題・p=2は⌈log₂ min(w)⌉ ≤ min(v₂(n_r),v₂(n_s))・奇素数はv_p(d_φ) ≤ min(v_p(n_r),v_p(n_s))）、消費変数u[φ][r] = v_φ(g_r)・予算B[φ][r] = v_φ(x^{n_r}+1) = 2^{v₂(n_r)}・保持w = B−uだけで「v₂(ord(τ|_K)) = A ⟺ ∃φ・2-topペアでmin(w) ≥ 2^{A−1}+1（第二最大座標の予算はちょうど2^Aなのでgはφ深さの半分未満しか消費できない）」「奇素数pはE_p = v_p(d_φ)なるφがp-topペアで両cofactorに生存すればwitness」と読める（GSIDE-TIGHT: (n, u)のみでtightness決定・cofactor構造不要）+ 単調性MONO: g'_r | g_r（脱消費）ならord(τ|K(g)) | ord(τ|K(g')) かつ mg(g) ≤ mg(g')（位数と最小生成元数は消費に関して整列単調・C1 = MONO+FULL・tight集合と{mg ≥ t}は割り算上集合）+ 修復可能性REPAIR: 喪失素数の候補集合は決して空でない（p=2はφ = x+1・奇素数pはΦ_{p^{E_p}}の既約因数が常に候補）ので全ての素数喪失は消費損失であり、最小脱消費量（φ冪個数）が有限で明示的に計算できる + クラス不変性CLASS-INV: ord(τ|_K)は加群同型類の不変量でGはnのみの関数なのでtightnessは(加群類, n)の関数・K3246衝突クラス内ではord・tightness・喪失素数集合は全て同一でペア順位ベクトルの割り当てのみが異なる（A/Bで(3,1,1) vs (1,3,1)）。K3244 open「TIGHT witness喪失のg側特徴づけ」とK3246 open「衝突クラスでのTIGHT挙動」を解決。5807ケース ALL PASS・K3244センサス完全再現・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, witness, g-side-criterion, consumption, budget, retention, top-pair, monotonicity, divisor-upset, repair, de-consumption, class-invariance, module-invariant, order, tightness, any-parity, k-factor, census-anatomy
aliases: [g-side witness criterion, top pair reduction, consumption budget retention, prime 2 witness needs more than half the phi-depth retained, second max coordinate budget exactly 2^A, odd prime witness needs survival of order-p^E irreducible, tightness decided from lengths and g-valuations, consumption monotonicity of order and minimal generators, C1 as monotonicity plus full, tight tuples form divisibility up-set, every prime loss is a consumption loss, universal repairability, minimum de-consumption to restore a witness, tightness constant in joint collision classes, witness assignment is the only collision-varying datum, tightness not a module invariant, x+1 carries the 2-witness in 96.8 percent]
relations:
  - type: resolves-open
    target: K3244
    note: "K3244 open「TIGHTのwitness集合のより閉じた特徴づけ（どのg_rの組が素数pを喪失させるかのg側からの判定式・censusでは素数2の喪失が支配的だがg構造との対応は未整理）」を解決。答え: (1) TOPPAIR補題でwitness探索はp-topペア（min(v_p(n_r),v_p(n_s)) = v_p(G)）に削減される。(2) 消費変数u[φ][r] = v_φ(g_r)と予算B[φ][r] = 2^{v₂(n_r)}だけでwitnessの有無が読める: p=2はmin(w) ≥ 2^{A−1}+1（2-topペアの第二最大座標は予算2^Aなのでgがφ深さ2^{A−1}個以上消費するとそのφはwitnessを失う・censusで2-witnessの96.8%がφ=x+1で運ばれるので素数2の脆さの正体は(x+1)-消費）、奇素数pはv_p(d_φ) = E_pなるφのp-topペアでの両側生存。(3) MONO: 消費はordもmgも増やせない（整列単調）・tight集合は割り算上集合。(4) REPAIR: 喪失は常に消費損失で最小脱消費量が計算できる（census: 素数2は1-4冪で80%が修復可能）。"
  - type: resolves-open
    target: K3246
    note: "K3246 open「衝突クラスでのTIGHTの挙動: 同じKでもP_jointが違えばペアワイズwitness構造が違うはずで、ord(τ|_K)は同じでもGとのtight比較が変わりうるか」を解決。答え: 変わらない。ord(τ|_K)はF₂[x]-加群同型類の不変量（τ=x作用そのもの）でGはnのみの関数なので、tightnessは(加群類, n)の関数。同一(n, 加群類)のP_joint衝突グループ内ではord・tightness・喪失素数集合は完全に同一で、変わりうるのはどのペアがどの素数を運ぶかの割り当て（ペア順位ベクトル）のみ。A/Bで確認: 両者ord=3・G=12・untight・喪失{2}でペア順位は(3,1,1) vs (1,3,1)。センサス1843個の(n,類)グループ中13がP_joint多重・62がペア順位ベクトル多重（割り当て曖昧性はP_joint超過）。"
  - type: extends
    target: K3245
    note: "K3245 GEN（mg = max_φ max(0, #{r: w[φ][r] ≥ 1}−1)）とK3244 TIGHTを統一: 両者とも保持行列w = B−uの単調関数で、mgはwの生存の幅・tightnessはtopペア上のwの深さを読む。消費（任意のv_φ(g_r)の増加）は両方を同時にしか縮小できず、トレードオフは存在しない（MONO）。censusのmg×tightクロス集計（mg0 1354/1285・mg1 1468/1010・mg2 306/277・mg3 51/35・mg4 12/0・mg5 2/0）は鋭い相関なしで、2つの読みが本質的に異なることを裏付ける。"
  - type: extends
    target: K3244
    note: "K3244 TIGHTのwitness条件を消費変数で再定式化し、TOPPAIR補題（非topペアはE_pに到達不能）で探索空間を削減。K3244 C1（ord | G）はMONO+FULL（g=1は無消費でord(1) = G）からの系として再証明。K3244センサス（core+ext 5800でtight 3193/2607・喪失素数2:1632, 3:849, 5:247, 7:78, 11:38, 13:12）を完全再現。"
  - type: related
    target: K3243
    note: "C1（ord(τ|_K) | G）の別証明（MONO+FULL）を供給。11×11枝刈りへの接続: GSIDE-TIGHTは長さタプルとg付値だけからann(K)の位数とtightnessをO(プール×ペア)の整数演算で計算でき、cofactor多項式の構築が不要。per-primeのwitness判定はtopペア局所。"
  - type: extends
    target: K3247
    note: "算術基盤B2（予算式 v_φ(x^n+1) = 2^{v₂(n)}）とB3（位数公式 ord(x mod φ^c) = d_φ·2^{⌈log₂c⌉}）はK3247（0905zセッション・08:36Z出版）のORD定理・評価値補題の帰属（本キットは独立再証明 + 直接べき乗216アンカーで機械照合）。GSIDE/TOPPAIR/MONO/REPAIR/CLASS-INVはK3247と重複しない（K3247は位数公式そのものとPINT整除性・本項はwitnessのg側判定式と単調性）。K3247 open「PINTのTIGHT witness条件への適用（tight/untight境界の細かい読み取り）」の方向を、消費変数での完全判定式として実装したのが本項。出版前の最新main再取得でK3247番号の衝突を検出しK3248に再採番（AGENTS.md規約・K3243優先権事件と同一手順）"
artifacts:
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/README.md
    role: proof
    note: "完全証明書: 算術基盤（d_φ奇・B2予算式・B3位数式・CRT・B5 max-min恒等式）・TOPPAIR・GSIDE-2/ODD/TIGHT・MONO（+4系）・REPAIR（候補集合非空の証明: x+1とΦ_{p^E}因数）・CLASS-INV・検証設計（3ルート位数照合・アンカー群）・census anatomy（2-witnessキャリア96.8%がx+1・修復コスト分布・mg×tight・モジュールクラス192/103複数n/52 tight変動）・not-claimed"
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/scripts/grid_gside_witness_consume_verify.py
    role: verifier
    note: "検証器。core 3728（K3243-K3246同一ケース空間）+ ext 2072 + K3246 A/B 2 + worked examples 5 = 5807ケース。per-case: 予算アンカー・保持アンカー・位数3ルート一致（pairwise cof・ann閉形式・uのみg側予測）・C1・TOPPAIR・per-prime witness予測・tight予測・MONO脱消費/消費ステップ・REPAIR適用（記録候補で最小脱消費を実行し素数が復ることを確認）。stdlibのみ・決定的・約0.8秒・exit 0"
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/outputs/grid_gside_witness_consume_verify.json
    role: data
    note: "決定的JSON: meta（5807ケース・fail 0）+check_counter（ord_routes/ord_gside/tight_pred 5807・mono_de 5326・mono_con 5327・repair_apply 2861・ord_formula_anchor 216）+census（tight 3193/2607・喪失素数ヒストグラムK3244完全一致・修復コスト分布・witness2キャリア553/19/28・mg×tight・クラス統計192/103/52・K3246再現191/6・(n,類)グループ1843/13/62）+反例A/B（ord/tight/喪失同一・ペア順位(3,1,1) vs (1,3,1)）+worked examples 5件"
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/outputs/grid_gside_witness_consume_verify.log
    role: data
    note: "クリーン実行のstdout（RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-gside-witness-consume-0845z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "検証キット ALL PASS: 5807ケース・fail 0・exit 0・決定的（byte-identical再実行2回）・stdlibのみ・約0.8秒。位数3ルート照合（pairwise cof・ann閉形式・uのみg側予測）5807・per-prime witness予測とtight予測5807全一致・MONO 5326+5327ステップ全成立・REPAIR適用2861/2861（喪失素数2856インスタンス+ce/we）・位数公式アンカー216（直接べき乗+最小性）。回帰アンカー: K3244センサス完全再現（tight 3193/2607・喪失素数ヒストグラム6素数完全一致）・K3246センサス再現（191クラス・6衝突）。手検証例: (2,2) g=(x+1,1)最小untight（ord 1・G 2・修復コスト1）・(6,10,15) g=1 FULL tight（ord 30 = G）・K3244 (6,6,6) gem（cof=(27,7,5)・ペア位数(3,2,1)・lcm 6 = G・全ペアuntightなのにtight・各素数が別ペアでwitness）・A/B（同一加群類・ord 3・G 12・喪失{2}・ペア順位(3,1,1) vs (1,3,1)）"
open_questions: "2-witnessのキャリア解剖の続き: 高次φのみが2-witnessを運ぶ19ケース（x+1が消費で死んでも高次φが救う条件の特徴づけ）・修復コストの大きいケースの解剖（コスト18の1ケース）。MONOの量子化: 消費1単位あたりのord/mgの変化の期待値・tight境界に正確に乗るケースの分布。K3246残open（at-riskクラス内衝突の完全特徴づけ・P_joint同値類の組合せ論）とK3245残open（SPL分裂の標準性・全x同変分裂の分類）は不触。q点版・固定幅盤へのGSIDE/MONO/REPAIR移植（odd qでは予算式B2が変形するのでwitness条件の再導出が必要）"
date: 2026-12-25
session: 2026-12-25 0845z fastlane
---

# g側witness判定式・消費単調性・普遍修復可能性・クラス不変性

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

K3238/K3239/K3244/K3245設定で、消費u[φ][r] := v_φ(g_r)・予算
B[φ][r] := v_φ(x^{n_r}+1) = 2^{v₂(n_r)}（d_φは常に奇・φ | x^n+1 ⟺ d_φ | n）・
保持w[φ][r] := B − u = v_φ(cof_r)とおくと:

1. **TOPPAIR（topペア削減）**: ペア(r,s)がord(τ|_K)の素数p成分
   v_p(G)に寄与できるのはp-topペア（min(v_p(n_r), v_p(n_s)) = v_p(G)）の
   ときのみ。奇素数はv_p(d_φ) ≤ min(v_p(n_r), v_p(n_s))、p=2は
   ⌈log₂ min(w)⌉ ≤ min(v₂(n_r), v₂(n_s))。
2. **GSIDE-2**: A = v₂(G) ≥ 1のとき
   v₂(ord(τ|_K)) = A ⟺ ∃φ・2-topペア(r,s): d_φ | gcd(n_r,n_s) かつ
   min(w[φ][r], w[φ][s]) ≥ 2^{A−1}+1。
   2-topペアではmin(w) ≤ 2^Aが自動なので条件は「⌈log₂ min⌉ = A」と同値。
   第二最大座標の予算はちょうど2^Aなので、その座標のgはφ深さの
   半分未満（≤ 2^{A−1}−1）しか消費できない。
3. **GSIDE-ODD**: 奇素数p（E_p = v_p(G) ≥ 1）は
   v_p(ord(τ|_K)) = E_p ⟺ ∃φ（v_p(d_φ) = E_p）・p-topペア(r,s):
   d_φ | gcd(n_r,n_s) かつ min(w[φ][r], w[φ][s]) ≥ 1（両側生存）。
4. **GSIDE-TIGHT**: tight（ord = G）⟺ Gの各素数が上記の意味で
   witnessされている。判定手続きは(n_r, u[φ][r])のみに触れる
   （cofactorを構築しない）。per-primeの精確値もuのみで予測可能。
5. **MONO（消費単調性・TIGHT×GEN統一）**: g'_r | g_r（∀r・脱消費）なら
   ord(τ|_K(g)) | ord(τ|_K(g')) かつ mg(g) ≤ mg(g')。位数と最小生成元数
   は消費に関して整列単調で、消費はどちらも増やせない。
   系: (i) tightなg組は割り算上集合（g' | g・g tight ⟹ g' tight）
   (ii) {mg ≥ t}も同様 (iii) C1（ord | G）= MONO + FULL
   （g=1は無消費・ord(1) = G）(iv) mgは保持の幅・tightnessは
   topペア上の保持の深さを読む（別々の読み・censusで相関なし）。
6. **REPAIR（普遍修復可能性）**: 喪失素数の候補集合は非空
   （p=2はφ=x+1が常に候補・奇素数pはΦ_{p^{E_p}}の既約因数が常に候補）。
   したがって全ての素数喪失は消費損失であり（構造損失は存在しない）、
   最小脱消費量（φ冪の個数）は有限で明示計算でき、その分だけgから
   φ冪を外せば修復後のケースでその素数がwitnessされる。
7. **CLASS-INV（衝突クラスでのTIGHT挙動）**: ord(τ|_K)は加群同型類の
   不変量・Gはnのみの関数なのでtightnessは(加群類, n)の関数。
   K3246衝突グループ（同一n・同一加群類・異なるP_joint）では
   ord・tightness・喪失素数集合は完全同一で、ペア順位ベクトルの
   割り当てのみが異なる。同一加群類でもnが違えばtightnessは変わりうる
   （census 52クラス・tightnessは加群不変量でない・ordは不変量）。

## census anatomy（有限データ・core+ext 5800）

- K3244完全再現: tight 3193/2607・喪失素数2:1632, 3:849, 5:247,
  7:78, 11:38, 13:12。
- **2-witnessのキャリア**: A ≥ 1かつ2-witnessedの600ケース中
  φ=x+1のみ553・高次φのみ19・両方28（x+1が96.8%）。素数2の脆さの
  正体: 2-witnessはほぼ常に(x+1)-アドな現象で、第二最大座標の
  x+1予算はちょうど2^Aなので2^{A−1}個の消費で死ぬ。
- 修復コスト（素数2）: {1:481, 2:544, 3:257, 4:243, 5:45, 6:40,
  7:3, 8:3, 9:3, 10:9, 11:2, 13:1, 18:1}・奇素数は1-2単位
  （3:590/259, 5:172/75, 7:65/13, 11:27/11, 13:8/4）。
  2856喪失インスタンス全てが計算された脱消費で修復確認済み。
- mg×tight: mg0 1354/1285・mg1 1468/1010・mg2 306/277・mg3 51/35・
  mg4 12/0・mg5 2/0（鋭い相関なし・MONO辞書の予測と整合）。
- 加群クラス192（103クラスが複数n・52クラスがtight変動）・
  K3246再現191クラス/6衝突・(n,類)グループ1843中13がP_joint多重・
  62がペア順位ベクトル多重。

## 検証 (computed・有限ケース照合 + §主張の全称証明)

5807ケース（core 3728 + ext 2072 + A/B 2 + worked examples 5）で
ALL PASS・fail 0・exit 0・決定的（byte-identical再実行2回）・
stdlibのみ・約0.8秒。per-case: 予算・保持アンカー・位数3ルート一致
（pairwise cof・ann閉形式・uのみg側予測）・C1・TOPPAIR・per-prime
witness・tight予測・MONO脱消費/消費ステップ（5326+5327）・
REPAIR適用（2861/2861）。位数公式（ord(x mod φ^c) = d_φ·2^{⌈log₂c⌉}）
は216組で直接べき乗+最小性検証。

## エピステミック状態

- POI/PAT/TIGHT/FULL/C4はK3244・GENはK3245・加群分類はK3239・位数公式ORDと評価値補題はK3247（0905z・本キットは独立再証明）の定理。
  本項の新規はTOPPAIR・GSIDE-2/ODD/TIGHT（消費変数での再定式化と
  純(n,u)決定手続き）・MONO・REPAIR・CLASS-INV。
- センサス統計は有限データ。11×11空盤UNKNOWN不変・verdicts不消費・
  check.py/build.py未実施（repo checkoutなし・慣例開示）。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsへ）。
- K番号は仮番号扱い（AGENTS.md規約）。
