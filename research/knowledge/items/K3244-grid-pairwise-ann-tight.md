---
id: K3244
title: "ペアワイズ零化イデアル定理PAT: ann(K) = lcm_{r<s} gcd(cof_r, cof_s)（K3243 C1のdivisibilityをequalityに強化・第二最大値=ペア最小値の最大という補題L1から導出・3ルート照合: K3239閉形式・純多項式lcm・直接核の制限シフトの最小多項式）+ ペアワイズ位数恒等式POI: ord(τ|_K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s))（行列位数+約数最小性で直接照合）+ TIGHT: ord = Gの完全特徴づけ（素数ごとのwitness条件: 奇素数pはp^{E_p} | d_φなるφがどこかのペアgcdを割る、p=2は⌈log₂ v_φ(gcd)⌉ = A・per-prime精確なv_p(ord)予測つき・K3243 open[0]を解決）+ FULL: g_r = 1なら常にtight（3649タプルセンサス）+ C4: ペアワイズgcdの多重集合が加群K全体をF₂[x]同型を除いて決定（三角形数再構成・17704チェック・ann単独では決定しないのでPATより真に強い）+ 半単純性・τ=idのペアワイズ再定式化。5800ケース+3649フルケース ALL PASS・K3243センサス再現(3728/1900)・決定的・proved"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, product-code, grid, kernel, module-structure, invariant-factors, annihilator, pairwise-gcd, lcm, order, tau-action, order-bound, tightness-criterion, per-prime-witness, semisimple, tau-id, any-parity, k-factor, module-determination, full-code, census-anatomy
aliases: [pairwise annihilator theorem, ann equals lcm of pairwise gcds, second max equals max over pairs of min, pairwise order identity, ord tau equals lcm of pairwise orders, tight criterion for order dividing lcm pairwise gcds, per-prime witness condition, full code always tight, pairwise gcds determine the kernel module, triangular number reconstruction of dropped factors, prime 2 most fragile, all pairs untight but globally tight]
relations:
  - type: resolves-open
    target: K3243
    note: "K3243 open_questions[0]「ord(τ|_K) = G（lcm pairwise gcds）がtightになる条件の普遍特徴づけ（census 1900/3728・(6,10,15)型の pairwise gcd がペアごとに素なときtightになりやすいが未証明）」を解決。答え: tight ⟺ Gの各素数pについてwitnessが存在する。奇素数p（E_p = second-max_r v_p(m_r) ≥ 1）: p^{E_p} | d_φ（根の位数）なる既約φがどこかのペアgcd(cof_r,cof_s)を割ること。p=2（A = second-max_r v₂(n_r) ≥ 1）: あるφとペアでv_φ(gcd(cof_r,cof_s)) ∈ (2^{A−1}, 2^A]（⌈log₂ v⌉ = A）。素因数分解の一意性からper-prime条件の論理積が全体のtightと同値。（6,10,15)の観察はFULL定理（g_r = 1なら常にtight）として一般化。census anatomy: 素数2が最も壊れやすい（2607 untight中1632ケースで2が喪失・witnessは上位2-adicのcofactorが共通φで深さ2^{A−1}超を保つ必要がありgによる(x+1)-冪の消費に敏感）"
  - type: extends
    target: K3239
    note: "K3239の分類（不変因子=付値からargmax1個を除いたもの）からann(K) = ∏φ^{second-max v_φ(cof_r)}が出るが、second-max = max_{r<s} min（補題L1・自明だが本キットの核）により ann(K) = lcm_{r<s} gcd(cof_r, cof_s) というペアワイズ等式が従う。K3243 C1の証明は ann | lcm gcd(cof) の片側しか使っていなかったので、equalityへの強化が新規。さらにC4: ペア最小値の多重集合{min(v_φ(cof_r),v_φ(cof_s))}はsortedプロファイルs_1≥…≥s_kに対し{s_j: 多重度j−1}であり、三角形数方程式μ = (m−1)m/2 − (j0−1)j0/2を上から解くと脱落多重集合{s_2..s_k}が一意に再構成できる。よってペアワイズgcdの多重集合がKの不変因子分解全体を決定する（annはφごとのmaxしか保持せずKを決定しないので、C4はPATより真に強い）。17704 per-φ再構成チェック全一致"
  - type: extends
    target: K3243
    note: "C1（ord | G）の1行再証明: gcd(cof_r,cof_s) | x^{gcd(n_r,n_s)}+1・ord(x mod x^g+1) = gなので各ペア項はgcd(n_r,n_s)を割り切り、POIからord | G。またC2（半単純性）とτ=id境界のペアワイズ再定式化: 半単純 ⟺ 全ペアgcdが無平方（K3243 C2と同値だがペアごとの判定で読める）・τ = id ⟺ 全ペアgcd ∈ {1, x+1}。K3243のcensus（3728ケース・tight 1900）を同一ケース空間で完全再現（ordをペアワイズルートで計算しても1900・K3243のann-routeと一致・独立な整合アンカー）"
  - type: related
    target: K3238
    note: "k=2ではPATはann = gcd(cof_1,cof_2)（K3238 T3の既知の特別場合）に、全同一因子ではann = cof（T5）に帰着。dim K = W − deg lcm(cof_r)（T2）は回帰として全coreケースで再検証。FULL定理の証明にはgcd(x^m+1,x^n+1) = x^{gcd(m,n)}+1（K3238/K3243でも使用）とord(x mod x^g+1) = gを使用"
  - type: related
    target: K3241
    note: "TIGHTの証明の上界で使う事実: φ | cof_r ∩ cof_s ⟹ d_φ | gcd(m_r,m_s)（v_p(d_φ) ≤ E_p）・v_φ(gcd(cof_r,cof_s)) ≤ 2^{min(a_r,a_s)} ≤ 2^A（a_r > Aは高々1個）。これはテンソル側の対角輸送の位数解析（K3241 g_T | x^D+1）と同じ『長さのペアワイズgcdが全てを統制する』構造のμ側対応物"
artifacts:
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/scripts/grid_pairwise_ann_tight_verify.py
    role: verifier
    note: "PAT/POI/TIGHT/FULL/C4の検証器。core 3728ケース（K3243キットと同一の221タプル・同一サンプリング・行列アンカー付き: H(T) = 0・per-φフラグジャンプでv_φ(m_T) = v_φ(H)を固定・T^ord = I+約数最小性・dim回帰）+EXT 2072ケース（追加タプル・polyのみ）+FULL 3649タプル（2タプル≤100・3タプル≤20で積≤8000・4タプルエントリ2..6・k=5,6サンプル・polyのみ）+C4再構成17704。stdlibのみ・決定的（byte-identical・elapsed欄以外）・約0.4秒・exit 0。direct側はK3243キットと同じspread行列消去系（特徴標も付値も使わない生F₂線形代数）"
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/outputs/grid_pairwise_ann_tight_verify.json
    role: data
    note: "決定的JSON: meta（core 3728・ext 2072・full 3649/3649 tight・K3243センサス交差検証match=true）+check_counter（PAT_poly 5800・POI_poly 5800・PAT_mat 3728・POI_mat 3728・TIGHT 5800・C4 17704・C1 5800・vp_exact/v2_exact 5800・k2 3816・identical 71・PAT_jump 2567）+ヒストグラム（tight 3193/2607・fail_primes 2:1632 3:849 5:247 7:78 11:38 13:12・all_ptight 2975/2825・tight_but_pair_untight 218）+per_tupleロールアップ+worked examples 15件+fails（0）"
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/README.md
    role: proof
    note: "完全証明書: 帰属明示（分類はK3239・PATはK3239+L1の誠実な係・新規は等式化・POI・TIGHT・FULL・C4）・補題L1・PAT（3ルート: 閉形式値・純多項式・最小多項式m_T = H・ann(K) = (m_T)の理由も記述）・POI（lcm上のx位数=lcm・約数最小性）・C1の1行再証明・TIGHT（per-prime witness・上界の証明・v_p(ord)の精確予測）・FULL・C4（三角形数再構成の完全証明・annはKを決定しないのでC4がPATより強い点）・半単純/τ=idのペアワイズ再定式化・検証設計（3ルート照合・K3243センサス再現）・census anatomy（素数2の脆さ・218 tight-but-pair-untight・(6,6,6) gem: cof = (27,7,5)でペア位数3,2,1のlcmが6 = G・全ペアuntightなのに全体tight）・not-claimed（不変因子多重度はペアワイズlcm/gcd式ではなく再構成経由のみ・census統計は有限データ・q点版未到達・11×11不変・verdicts不消費・check.py/build.py未実施・サンドボックスリセット事故の開示）"
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/outputs/grid_pairwise_ann_tight_verify.log
    role: data
    note: "クリーン実行のstdout（core=3728 ext=2072 full=3649 fail=0 PAT_poly=5800 POI_poly=5800 PAT_mat=3728 POI_mat=3728 TIGHT=5800 C4=17704 FULL=3649 tight_core=1900・RESULT: ALL PASS・exit 0）"
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/MANIFEST-sha256
    role: manifest
  - path: research/experiments/grid-pairwise-ann-tight-0730z-20261225/MANIFEST-dependencies.txt
    role: manifest
evidence: "証明: kit README（L1・PAT・POI・TIGHT・FULL・C4すべて完全証明。核: (1) L1: second-max = max_{r<s} minはペアの最小の最大が上から2番目 (2) PAT: v_φ(ann) = second-max（K3239の脱落構造）= v_φ(lcm ペアgcd)（L1）(3) POI: x^s ≡ 1 mod lcm ⟺ 各h_iで≡1 (4) TIGHT: v_p(ord) = max witness値で、d_φ | gcd(m_r,m_s)とv_φ(gcd) ≤ 2^min(a_r,a_s) ≤ 2^Aの上界からwitness ⟺ v_p(ord) = v_p(G) (5) FULL: gcd(x^m+1,x^n+1) = x^{gcd}+1の位数はgcdそのもの (6) C4: ペア最小値多重集合{s_j^{j−1}}から三角形数で{s_2..s_k}を一意再構成）。機械検証: 5800ケースでTIGHT予測がtight実際と完全一致+per-primeのv_p(ord)精確予測も全一致・PATは3ルート・POIは行列位数+約数最小性・C4は17704再構成・FULLは3649/3649・K3243センサス(3728/1900)再現。手検証例: (2,2) g=(x+1,1)が最小untight（H = x+1・ord 1・G 2・素数2喪失）・(6,6,6) g=(x²+x+1, x⁴+x³+x+1, (x²+x+1)²)でcof = (27,7,5)・ペア位数3,2,1・全ペアuntightだがlcm = 6 = Gでtight（各素数が別のペアでwitnessされる）"
open_questions: "TIGHTのwitness集合のより閉じた特徴づけ（どのg_rの組が素数pを喪失させるかのg側からの判定式・censusでは素数2の喪失が支配的だがg構造との対応は未整理）・C4の逆: Kの不変因子からペアワイズgcd多重集合を復元する多項式時間アルゴリズムの有無（再構成は示したが逆写像の構成的記述はしていない）・K3239の残open（τ軌道構造・生成元・τ不変補空間）は引き続き不触・辞書の関手的定式化（K3243から継承）・q点版・固定幅盤・11×11枝刈りへの接続（PATによりannはペアごとのgcdだけで決まるので、長さのペアワイズgcd構造が分かればgの選択ごとのKの零化イデアルが組合せ論的に読める）"
date: 2026-12-25
session: 2026-12-25 0730z fastlane
---

# ペアワイズ零化イデアル定理・位数恒等式・tight条件の完全特徴づけ・加群決定性

## 主張 (proved・全称・任意k≥2・任意gcd・任意パリティ)

K3238設定（N = ∏n_r・cof_r = (x^{n_r}+1)/g_r・K = ker μ・τ = x作用・
G = lcm_{r<s} gcd(n_r,n_s)）で:

1. **PAT（ペアワイズ零化イデアル定理）**:
   **ann(K) = lcm_{r<s} gcd(cof_r, cof_s)**。
   K3243 C1の証明が使ったのは ann | lcm gcd(cof) の割り切り側のみ。
   逆向き（lcm gcd(cof) | ann）が補題L1（second-max = maxペアmin）から
   出て等式になる。3ルートで照合: K3239閉形式・純多項式演算・
   直接核の制限シフトTの最小多項式（H(T) = 0とper-φフラグジャンプで
   m_T = H、ann(K) = (m_T)）。
2. **POI（ペアワイズ位数恒等式）**:
   **ord(τ|_K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s))**。
   ord(τ|_K)はペアごとのx位数だけから決まる。行列側は
   T^ord = Iと全真約数sでのT^s ≠ I（約数最小性）で直接照合。
3. **TIGHT（tight条件の完全特徴づけ・K3243 open[0]の解決）**:
   ord = G ⟺ Gの各素数pにwitness:
   - 奇素数p（E_p = second-max_r v_p(m_r)）: p^{E_p} | d_φなるφが
     どこかのペアgcd(cof_r,cof_s)を割る
   - p = 2（A = second-max_r v₂(n_r) ≥ 1）: あるφとペアで
     v_φ(gcd(cof_r,cof_s)) ∈ (2^{A−1}, 2^A]
   per-primeでv_p(ord)の精確値もwitnessの最大値として予測・全一致。
   K3243の予感「(6,10,15)型はtightになりやすい」はFULL定理
   （g_r = 1なら常にtight）として一般化: フル符号では
   gcd(cof_r,cof_s) = x^{gcd(n_r,n_s)}+1で各ペア項が自分のgcdと
   ちょうど一致する。
4. **C4（ペアワイズgcdによる加群決定）**:
   多重集合{gcd(cof_r,cof_s) : r<s}がKをF₂[x]-同型を除いて決定する。
   per-φでペア最小値の多重集合は{s_j: 多重度j−1}（sortedプロファイル
   s_1≥…≥s_k）であり、三角形数方程式を上から解くと脱落多重集合
   {s_2..s_k}（K3239の不変因子）が一意再構成される。
   annはφごとにmaxしか保持しないのでKを決定しない（C4はPATより真に強い）。
5. **系（ペアワイズ再定式化）**: 半単純 ⟺ 全ペアgcd無平方。
   τ = id ⟺ 全ペアgcd ∈ {1, x+1}。k=2: ann = gcd(cof_1,cof_2)。
   全同一: ann = cof。

## census anatomy（有限データ）

5800ケース（K3243と同一の3728+追加2072）: tight 3193 / untight 2607。
喪失素数別ケース数: 2→1632・3→849・5→247・7→78・11→38・13→12。
**素数2が最も脆い**（witnessは上位2つの2-adic cofactorが共通φで
深さ>2^{A−1}を保つことを要求し、g_rによる(x+1)-冪の消費に敏感）。
全ペアtight 2975 / 一部ペアuntight 2825・全体tightだが一部ペアuntight
218（ペアワイズtightは十分だが必要でない）・**全体tightなのに全ペア
untightがcoreにちょうど1件**: (6,6,6), g = (x²+x+1, x⁴+x³+x+1,
(x²+x+1)²)でcof = (27, 7, 5)・ペア位数3, 2, 1・lcm = 6 = G。
tightnessは本質的にper-primeでありper-pairではない。

## 検証 (computed・有限)

core 3728（行列アンカー付き・K3243キットと同一ケース空間・
tight 1900を再現）+ EXT 2072（追加タプル・polyのみ）+
FULL 3649タプル（フル符号・全tight）でALL PASS・決定的
（byte-identical）・stdlibのみ・約0.4秒・exit 0。
C4再構成17704 per-φチェック全一致。K3243センサスとの交差検証
（ordを別ルートで計算してもtight数1900が一致）は独立な整合アンカー。

## エピステミック状態

- 分類はK3239の定理。PATはK3239+L1の係（等式化が新規）。
  POI・TIGHT・FULL・C4が本項目の新規定理。
- 不変因子の多重度はペアワイズlcm/gcdの式としては与えられない
  （C4の再構成経由でのみ決まる）。census統計は有限データ。
- K3239の残open（軌道構造・生成元・τ不変補空間）には不触。
- 11×11空盤UNKNOWN不変・verdicts不消費・check.py/build.py未実施
  （repo checkoutなし・慣例開示）。
- セッション中にサンドボックスがリセットされ最初のビルドが消滅
  （07:31Z・n11レーンと同一現象）。検証器はゼロから再構築し、
  上記数値はすべてリセット後のクリーン実行による。
- q点版・固定幅盤・r人対戦・d次元版には未到達（open_questionsへ）。
- K番号は仮番号扱い（AGENTS.md規約）。
