successfully downloaded text file (SHA: 89498ce7ef44e68ad00be33a733f287c9416d826)id: K2855
title: "ktpi レイ no-resumption 強化: 厳密スイープ j=601..1300 全 700 NOFAIL（j≤1300 の 1260 メンバー化）+ 整数 dip 法則 cos(4nφ) を n=3,4,5 で 15 桁検証（j=678/904/1130）+ プラトー帯の発見（dip 構成窓 {k−4n, k/2−3n, 2n, k/2+n, k} が s_frac ≈ 0.2 まで float 厳密に勝ち続ける・n=1 は √2/8 で終端・n≥3 の境界は 1/5 と 1e-4 以内で整合・b_n → 1/5 予想）+ 構造 6 点の無条件証明書（n=2 整数 dip j=452・族 dip（1/3-frac j=301・2/3-frac j=377・ともに n=1）を含む・本環境天井 k=9944）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2675
  note: K2675 の 3 つの残領域へ の直接拡張。(1) 厳密候補窓スイープを j≤600 から j≤1300 へ延長し 700/700 NOFAIL（全体で j=41..1300 の 1260 メンバー全 NOFAIL）。(2) シャドウ窓恒等式 xspan = minTT·cos(4nφ) [PROVED] の検証点を n=1,2 から n=3,4,5 へ拡張（j=678/904/1130、15 桁完全一致）。(3) 新現象「プラトー帯」: dip 構成窓が dip 後も s_frac ≈ 0.2 まで float 厳密に最小窓であり続ける（n=3: 46 連続・n=4: 46・n=5: 45・n=1: 39・n=2: 40+再侵入 1）。恒等式の有効範囲は「s* 小」より遥かに広く、隣接性条件 s* < 1/4 の内側の b_n ≈ 0.2 まで持続することを計算で確定。境界 b_n は n=1 で √2/8（K2675 帯 1 の対角窓下回り閾値と一致）、n≥3 で 1/5 と 1e-4 以内。[CONJECTURE] b_n → 1/5。n≥3 のプラトー直後の勝者窓は対角窓でなく +1 シフト混合窓 {2n+1, k/2−3n−1, k/2+n+1, k−4n−1, k} であり、一次交差理論が n≥3 を説明しない点を計算で特定。無条件証明書は j≤266 から構造 6 点（j=267/301/350/377/420/452、全 CERT-NOFAIL）へ拡張し、K2675 の未解決リスト「全 n の 1/3, 2/3 dip」を n=1（両 frac・j=301 と j=377）について閉じた（n=2 の j=527/603 は k=11594/13266 で天井超過・スイープのみ）。本環境の証明書天井は k=9944（j=493 の k=10846 は OOM・exit 137）。
artifacts:
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/scripts/ktpi_sweep_hi.py
  role: solver
  note: ktpi_sweep.py（公刊キット verbatim）の 1 行改変: 16 行目 sys.set_int_max_str_digits(200000)→600000。j≥1167 で minTT が 20 万桁を超えるため必須。キットスクリプト自体は不改変・j≤1166 に使用
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/scripts/plateau_analysis.py
  role: analysis
  note: プラトー帯解析ドライバ（NOFAIL センサス・整数 dip 検証・プラトー block 検出・break 点と勝者窓 rung 分類・構造点表）
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/sweep-601-780-slim.jsonl
  role: data
  note: j=601..780 の 180 厳密スイープレコード（slim 化）。全 NOFAIL
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/sweep-781-950-slim.jsonl
  role: data
  note: j=781..950 の 170 レコード。n=3 dip j=678 は前ファイル・n=4 dip j=904 を含む。全 NOFAIL
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/sweep-951-1130-slim.jsonl
  role: data
  note: j=951..1130 の 180 レコード。n=5 dip j=1130 を含む。全 NOFAIL
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/sweep-1131-1300-slim.jsonl
  role: data
  note: j=1131..1300 の 170 レコード（ktpi_sweep_hi.py で計算）。全 NOFAIL
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/plateau-n1-slim.jsonl
  role: data
  note: n=1 プラトー帯の再スイープ j=227..275（49 レコード）。プラトー j=227..265・break j=266（勝者 = 奇数 8 分点対角クラスタ窓 {731, 2194, 3656, 5118, 5119}）
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/plateau-n2-slim.jsonl
  role: data
  note: n=2 プラトー帯の再スイープ j=453..505（53 レコード）。プラトー j=453..492・対角侵入 j=493,494・再侵入 j=495,496・最終 break j=497
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/det-41-147-226-452-slim.jsonl
  role: certificate
  note: 決定性検証: j=41,147,226,452 の再実行が公刊 det-slim.jsonl と浮動小数完全一致（リセット前後で 2 回実施し同一結果）
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/lean-struct-slim.jsonl
  role: certificate
  note: 構造 6 点の無条件証明書: j=267（n=1 break 直後）・301（1/3-frac 族 dip・n=1）・350・377（2/3-frac 族 dip・n=1）・420・452（n=2 整数 dip）。全 CERT-NOFAIL。j=452 の勝者窓は理論 dip 窓 {k, k/2+8, 4, k/2−6, k−8} と一致
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/plateau-analysis.txt
  role: data
  note: 全解析出力（dip 15 桁検証・block・break・構造点表）
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/outputs/MANIFEST-sha256.txt
  role: certificate
  note: 全出力ファイルの sha256
- path: research/experiments/ktpi-sweep-extension-2330z-20261222/README.md
  role: source
  note: 結果・エピステミック状態・再現手順・環境ノート（リセット再計算の記録を含む）
aliases:
- KTPI SWEEP EXTENSION + PLATEAU BANDS (computed): the rigorous candidate-window sweep of the ktpi ray (k=22j, t=7j, tie {k/2, k}) is extended from j <= 600 to j <= 1300: 700/700 NOFAIL, so j=41..1300 (1260 members) are all NOFAIL and the no-resumption [CONJECTURE] of K2675 now has sweep support through j=1300. The proved dip identity xspan = minTT*cos(4n*phi) is verified at the NEW integer dips n=3,4,5 (j=678/904/1130) with |diff| = 0 at 15 significant digits. NEW PHENOMENON, PLATEAU BANDS (computed): after each integer dip the mixed dip window rungs {k-4n, k/2-3n, 2n, k/2+n, k} remains the exact minimal top-side 5-consecutive window with shadow_ratio = cos(4*floor(s)*phi_j) float-exact (< 1e-15) over contiguous blocks: n=1: j=226..265 (39 re-swept), n=2: j=452..492 (40) + re-entry island j=496 (odd-eighth diagonal-cluster window wins at j=493,494), n=3: j=678..723 (46), n=4: j=904..949 (46), n=5: j=1130..1174 (45). So the identity's configuration validity in s* extends to b_n ~ 0.2, far beyond "s* small" and inside the consecutiveness bound s* < 1/4. Plateau-end boundaries in s_frac (last-in/first-out): b_1 in (0.172532, 0.176958) straddling sqrt(2)/8 = 0.176777 (the K2675 band-1 diagonal-undercut threshold), b_2 in (0.195003, 0.199429), b_3 in (0.199687, 0.204112), b_4 in (0.199922, 0.204348), b_5 in (0.195723, 0.200148); the intersection b_3∩b_4∩b_5 = (0.1999, 0.2001) contains 1/5 exactly. [CONJECTURE] b_n -> 1/5 monotonically. The first-order crossing (mixed window 8s*phi*m vs diagonal sqrt(2)*phi*m at s* = sqrt(2)/8) explains b_1 but NOT n >= 3, where the post-plateau winner is the +1-SHIFTED MIXED WINDOW {2n+1, k/2-3n-1, k/2+n+1, k-4n-1, k} (j=724/950/1175, ratios 0.974811/0.973399/0.999069), not a diagonal window; for n=1,2 the post-plateau winner is the odd-eighth diagonal-cluster window (j=266: {731, 2194, 3656, 5118, 5119} ~ {k/8, 3k/8, 5k/8, 7k/8, 7k/8+1}). All break members are NOFAIL (W < minTT but no D > W violation). UNCONDITIONAL CERTIFICATES (computed): lean pipeline at j=267 (first post-n=1-break), 301 (1/3-frac family dip, n=1), 350, 377 (2/3-frac family dip, n=1), 420, 452 (n=2 integer dip): all 6 CERT-NOFAIL; the published unconditional range [1,266] now includes the n=2 integer dip and the n=1,2 1/3-family dips, closing K2675's remaining-gap item "1/3, 2/3 dips at all n" for n=1 (both fracs) on this ray (the n=2 members j=527/603, k=11594/13266, remain beyond the k<=9944 certificate ceiling). Certificate ceiling of this environment: k=9944 (j=452, 86.5 s) works, k=10846 (j=493) OOMs (exit 137); n>=3 structural points remain sweep-only. A one-line variant ktpi_sweep_hi.py (digit limit 200000 -> 600000) was needed for j >= 1167 where minTT exceeds 200000 digits. 11x11 open-board UNKNOWN invariant; no verdicts consumed.

# ktpi スイープ拡張とプラトー帯 (k-ladder)

## 内容

1. **厳密スイープ拡張 [COMPUTED]**: ktpi レイ (k, t) = j·(22, 7) の
   厳密候補窓スイープを j=601..1300 に拡張（700 メンバー）。
   全員 NOFAIL。公刊分（j=41..600・560 メンバー）と合わせて
   j=41..1300 の 1260 メンバーが全て NOFAIL。K2675 の
   no-resumption [CONJECTURE] の厳密支持範囲が j ≤ 1300 に。
2. **整数 dip 法則の n=3,4,5 検証 [COMPUTED]**: j=678 (s=3.000523)・
   j=904 (s=4.000761)・j=1130 (s=5.000989) の各整数 dip で
   shadow_ratio = cos(4nφ_j) が 15 桁完全一致（|diff| = 0.00e+00）。
   [PROVED] 積和恒等式（K2675）の検証点が n=1,2 から n=3,4,5 へ。
3. **プラトー帯の発見 [COMPUTED・新現象]**: 整数 dip の混合窓
   rungs {k−4n, k/2−3n, 2n, k/2+n, k} は、dip の後も
   shadow_ratio = cos(4⌊s⌋φ_j) が float 厳密（< 1e-15）に成立する
   連続ブロック（プラトー帯）を形成する:
   n=1: j=226..265（本キット再スイープ 227..265・39）、
   n=2: j=452..492（40）+ 再侵入 j=496（j=493,494 は奇数 8 分点
   対角クラスタ窓が勝つ）、
   n=3: j=678..723（46）、n=4: j=904..949（46）、n=5: j=1130..1174（45）。
   恒等式の構成妥当性は「s* 小」を遥かに超え s* ≈ 0.2 まで
   持続する（隣接性条件 s* < 1/4 の内側）。
   プラトー終端境界 b_n（s_frac で last-in / first-out の括弧）:
   b_1 ∈ (0.172532, 0.176958) — √2/8 = 0.176777 を挟む
   （K2675 帯 1 の対角窓下回り閾値と一致）、
   b_2 ∈ (0.195003, 0.199429)（対角侵入の後）、
   b_3 ∈ (0.199687, 0.204112)、b_4 ∈ (0.199922, 0.204348)、
   b_5 ∈ (0.195723, 0.200148) — 積集合 b_3∩b_4∩b_5 = (0.1999, 0.2001)
   は 1/5 を厳密に含む。
   **[CONJECTURE] b_n → 1/5（単調）**。
   一次交差理論（混合窓 ≈ 8s*φm と対角窓 √2·φm の交点 s* = √2/8）は
   b_1 を説明するが n ≥ 3 を説明しない: n ≥ 3 ではプラトー直後の
   勝者窓は対角窓ではなく **+1 シフト混合窓**
   {2n+1, k/2−3n−1, k/2+n+1, k−4n−1, k}（j=724/950/1175・
   ratio 0.974811/0.973399/0.999069）であり、n=1,2 では奇数 8 分点
   対角クラスタ窓（j=266: {731, 2194, 3656, 5118, 5119} ≈
   {k/8, 3k/8, 5k/8, 7k/8, 7k/8+1}）が勝つ。break 点も全て NOFAIL
   （W < minTT だが D > W 違反なし）。
4. **構造 6 点の無条件証明書 [COMPUTED]**: リーンパイプラインで
   j=267（n=1 break 直後）・301（1/3-frac 族 dip・n=1）・350・
   377（2/3-frac 族 dip・n=1）・420・452（n=2 整数 dip）の 6 点が
   全て CERT-NOFAIL。公刊無条件範囲 [1,266] を超えて n=2 整数 dip
   と n=1,2 の 1/3 族 dip が無条件化され、K2675 の残領域リスト
   「全 n の 1/3, 2/3 dip」はこの族の n=1（両 frac）について閉じた
   （n=2 の j=527/603 は天井超過）。
   j=452 の証明書勝者窓は理論 dip 窓 {k, k/2+8, 4, k/2−6, k−8} と
   完全一致。本環境の証明書天井は k=9944（j=452・86.5 秒）で、
   k=10846（j=493）は OOM（exit 137）。n ≥ 3 の構造点（j=724+）は
   スイープのみ。
- type: extended-by
  target: K2856
  note: K2856 が本項の [CONJECTURE] b_n → 1/5 を n ≥ 3 で条件付き証明（交点方程式 + antecedent [COMPUTED] n=3..6）。さらに K2857 により本項の b_n bracket は「打ち切り候補集合（対角族 (2m+1)k//8 ± 3）の境界」であることが確定: 真の点集合の bracket は全 n で √2/8 を含む（b_2(true) ∈ (0.172872, 0.177298]、真の break j = 226n+40 系列）。n=2 の対角勝ちは j=493,494,495,497（j ≢ 0 mod 4 の covered メンバー全て）、再侵入は j=496 のみ（j ≡ 0 mod 4 で span-1 窓が候補から漏れるアーティファクト、K2857 coverage 法則）。
5. **桁数上限の回避**: j ≥ 1167 で minTT が 20 万桁を超えるため
   ktpi_sweep_hi.py（16 行目の int 文字列桁上限 200000→600000 の
   1 行改変）を使用。キットスクリプト自体は不改変。

## エピステミック状態

- スイープ判定は全て厳密整数計算（公刊キットと同一の候補族・
  勝者窓意味論）。cos(4nφ) 一致は 64 bit 固定小数比の解像度で
  |diff| < 1e-15。
- 恒等式自体は [PROVED]（K2675 積和恒等式）。プラトー帯・境界・
  勝者窓分類は [COMPUTED]（break メンバーのみの計算）。
- b_n → 1/5 は [CONJECTURE]。
- 全 j ≥ 41 の no-resumption は引き続き [CONJECTURE]
  （厳密スイープ j ≤ 1300・無条件証明書 j ≤ 266 + 構造 6 点）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
