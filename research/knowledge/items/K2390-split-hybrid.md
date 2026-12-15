---
id: K2390
title: "K2389次課題(b)決着 SPLITHYBRID: certifiedペア逆転の回収——phase-1停止点を最初の極値からper-side bound発火点（fin）まで伸ばした拡張sign-split walk（HYB-NF/HYB-PF・fin検査はr4クラス境界は既存bcheck内無料・極値更新直後はbcheck 1単位）でcertified項733,096→571,475=merged比−22.0%（SS 1,638,988=+123.7%から回収・exhausted 402,256→246,670=−38.7%）だがclosed項が406,255→1,051,558=+158.8%に過走査（深いfirst側極値が交叉を遅らせる構造的トレードオフ）しblanket 1,869,703/1,872,787=merged比+21.3/21.5%でまだmerged 1,541,607に及ばない——cap掃引（C∈{8,16,24,32,48,64,96}コスト単位）は全Cでuncappedより悪い（最良C=96: 2,100,974・C単調でfin伸ばし切りがPareto優越・否定結果）——第2設計TIGHT-MERGED walk（mergedの(r4,ux,uy)順序・閉鎖点・bcheck単位を完全維持しcertification判定だけglobal suffix boundからper-side suffix boundへ強化・tight ≤ mergedは構成的で機械検証）はblanket 1,541,012=−595=−0.04%（certified 732,533・exhausted 739→721ペア・closed完全同一・global suffix boundはmerged順序ではほぼ最適）——メニュー追加はper-(dm2,d²bucket) 2,561,658→**2,554,209=naiveの4.95%=新最良sound構成**（4グループがflip: 107/1 k=48→hyb_pf_walk・71/1 B=8→hyb_nf_walk・83/1 B=192→Bhnf=192・95/1 B=192→Bhnf=96・cap/tight候補はどのグループも選ばない）・per-pair oracle 2,406,976→2,406,778→2,406,646・early-brute 2,320,339→2,320,176→2,320,054——kit SPLITHYBRID_OK checks=6410614 failures=0・3回byte-identical・~40s/run・stdlibのみ・float不使用"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator]
aliases: [SPLITHYBRID, HYB-NF, HYB-PF, PHASE1-FIN-EXTENSION, CAP-SWEEP, TIGHT-MERGED-WALK, PER-DM2-BUCKET-EXT2]
relations:
  - {type: extends, target: K2389, note: "次課題(b)決着: certified逆転(+123.7%)の回収を2設計（phase-1 fin延長・cap掃引）とtight-mergedで定量測定。certified回収−22.0%達成だがclosed過走査+158.8%でblanketはmerged未達・メニュー追加としてper-(dm2,bucket) 2,561,658→2,554,209（新最良sound構成）"}
  - {type: depends_on, target: K2389, note: "kit（split_walk.py）のparts A/A5/B/C/D/E/F/Hをverbatim再利用（全出版pin再現・part H extendedメニュー2,712,834/2,561,658・oracle 2,406,976/2,320,339含む）・split_lists・per-side suffix boundの健全性論法を前提"}
  - {type: depends_on, target: K2388, note: "BAND-FINAL定理とper-side suffix bound（本kitのfin条件・tight-merged認証はその拡張）"}
artifacts:
  - {path: research/experiments/n11-split-hybrid-0800z-20261215/scripts/split_hybrid.py, role: measurement, note: "K2389 kit verbatim + part I（hybrid_walk_trace・CAP_GRID掃引・tight_lists・tight_band_walk_trace・part_i）・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/n11-split-hybrid-0800z-20261215/output/splithybrid-log.json, role: log, note: "SPLITHYBRID_OK checks=6410614 failures=0・parts a/a5/bc/d/e/f/i・hybrid/cap/tight比較・term type別費用・census・per-dm2/per-db baseline+extended..extended4 config表・oracles・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-split-hybrid-0800z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# certified ペア逆転の回収 (SPLITHYBRID)

K2389 次課題 (b) の決着。測定は K2370/K2378/K2381/K2384/
K2387/K2388/K2389 と同一の 229 合成局面（同一 LCG・568,836
ペア・126,518 未解決・NONE 28,682 ペア）。K2389 kit の
parts A〜H を verbatim で再利用（全出版 pin 再現・part H
extended メニューと oracle を含む）し、part I を追加した。

## 設計1: HYB（phase-1 fin 延長）

K2389 の SS walk は phase-1 を「最初の極値更新」まででしか
走査しないため、second 側走査中の certification に first 側の
per-side suffix bound が発火できず（running extreme が浅い）
certified 項が +123.7% に悪化していた。HYB は phase-1 を
first 側の bound 発火点（fin）まで伸ばす。fin 検査は r4
クラス境界では既存 bcheck 単位内（無料）・極値更新直後は
bcheck 1 単位（merged/split walk が bound 評価に払うのと
同じ単位）。健全性は SS と同一（per-side suffix bound の
単調性論法・解決一致・最終極値一致・閉鎖証明書の独立 O(1)
検証を機械検証・exhausted は SS 同様出現しない）。

## 命題

1. **HYB（computed）**: blanket HYB-NF 1,869,703 / HYB-PF
   1,872,787（merged 1,541,607 比 +21.3/+21.5%・SS の
   +46.2/+47.8% から大幅改善だが merged 未達）。
   **certified 項は回収**: 733,096 → 571,475（merged 比
   −22.0%・SS 1,638,988=+123.7% から逆転）。exhausted
   402,256 → 246,670（−38.7%）。**closed 項は過走査**:
   406,255 → 1,051,558（+158.8%）。phase-1 で深めた first
   側極値が交叉を遅らせる構造的トレードオフ。census
   HYB-NF: win 4,887 / tie 207 / loss 23,588・per-pair
   hindsight-best は 22,401 ペアで改善・5,840 で悪化
   （hindsight-best 合計 1,771,851）。
2. **CAP 掃引（computed・否定結果）**: phase-1 をコスト
   単位 C∈{8,16,24,32,48,64,96} で打ち切る変種は全 C で
   uncapped（fin まで）より悪い（最良 C=96: 2,100,974 /
   2,116,014・C 大側へ単調）。certified 費用は C 単調減少
   （C=8: 1,650,403 → C=96: 711,594 → uncapped: 571,475）・
   closed 費用は C=32 に内点最小（935,006）を持つが
   merged（406,255）に一切届かない。**fin まで伸ばし切る
   ことが cap グリッド上で Pareto 優越**（安い中間点は
   存在しない）。
3. **TIGHT-MERGED（computed）**: merged の (r4, ux, uy)
   順序・閉鎖点・bcheck タイミングを完全に維持し、
   certification 判定だけを global suffix bound から
   per-side suffix bound へ強化（sufB_pos_at ≤ suf_absB かつ
   next_pos_r4 − d2 ≥ 境界 r4 − d2 より tight ≤ merged は
   構式的・ペア毎に機械検証・閉鎖ペアの probe 数完全一致
   ・certified ペアの認証 r4 は merged 以下）。blanket
   **1,541,012 = merged 比 −595 = −0.04%**（certified
   732,533 = −563・exhausted 739 → 721 ペアで 402,224 =
   −32・closed 406,255 完全同一）。**global suffix bound は
   merged 順序ではほぼ最適**であり、per-side の tightness
   が利くのは側に集中した走査順（SS/HYB）のみ、という
   構造事実。
4. **MENU（computed）**: a-priori メニューに HYB 候補
   （hyb_nf_walk・hyb_pf_walk・Bhnf/Bhpf budget 族）を追加
   すると per-(dm2, d²bucket) 2,561,658 → **2,554,209 =
   naive の 4.95% = 新最良 sound 構成**。flip した 4
   グループ: 107/1（k=48 → hyb_pf_walk）・71/1（B=8 →
   hyb_nf_walk）・83/1（B=192 → Bhnf=192）・95/1（B=192 →
   Bhnf=96）。per-dm2 は不変 2,712,834。cap 掃引候補
   （Hcnf/Hcpf）と tight_walk 候補はどのグループも
   選ばない（ext3 == ext2 == ext4）。
5. **ORACLE（computed）**: per-pair oracle 2,406,976 →
   **2,406,778**（HYB 追加）→ 2,406,646（cap 掃引追加）・
   early-brute 2,320,339 → **2,320,176** → 2,320,054
   （tight_walk は oracle・メニューともに追加価値なし）。

## 検証層

- parts A〜G verbatim で全出版 pin 再現（part F の
  checks=4,719,084 含む）。
- part H pins（K2389 出版値）: NONE 28,682・merged blanket
  1,541,607・SS-NF 2,253,473・SS-PF 2,281,690・per-dm2
  extended 2,712,834・per-(dm2,bucket) extended 2,561,658・
  tightened extended oracle 2,406,976・early-brute extended
  oracle 2,320,339・extended ≤ baseline（全 config・全
  oracle）。
- part I 健全性: 全 HYB/cap/tight walk が merged walk と
  解決で一致・非閉鎖ペアの最終極値一致・全閉鎖に独立
  O(1) blocker 証明書・tight ≤ merged（ペア毎）・tight の
  認証は merged より遅くない（certified ペア）・閉鎖
  ペアの probe 数完全一致。
- SPLITHYBRID_OK checks=6,410,614 failures=0・3 回実行
  byte-identical（run log sha256 7ca0f76b…・JSON
  3b1b4b35…・stderr 空）・~40 s/run・stdlib のみ・float
  不使用・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。設計の健全性は機械検証
  （全ペアの解決一致 + 証明書の独立 O(1) 検証 + tight ≤
  merged の構成的確認）。**per-group 戦略表は census への
  拟合値であり普遍定数ではない**（dm2・d²は a-priori だが
  最適選択は census 依存・大領域 df-pn 局面では walk 側が
  さらに有利に作用する方向のみ）。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発は kit 直接編集（anchor 一意性 assert 付き
  編集スクリプト・py_compile・3 回 byte-identical）で実施。
  編集バグ3件（ラベル数 assert・oracle sums 宣言の隣接
  assumption・F14 の余分な波括弧）はすべて py_compile/即時
  assert で検出し修正、誤 PASS なし。
- 意義: K2389(b)「certified 逆転は回収できるか」への完全
  定量回答（回収できる: −22.0%・ただし closed +158.8% の
  構造的代償で blanket は merged 未達・cap では両立不可・
  tight-merged では certified 改善は −0.08% に留まる）、
  coordinator 実装に直結する a-priori 拡張メニューと
  **新最良 sound 構成 2,554,209 = 4.95%**、oracle 下界の
  更新（2,406,646 / 2,320,054）、および「global suffix
  bound は merged 順序でほぼ最適」という構造事実。
- 次課題:
  (a) 実 df-pn 探索局面での拡張表の再フィット（mount 必須・
      K2389(a)/K2388(a)/K2387(a)/K2384(a)/K2381(a)/K2378(a)
      と統合）。
  (b) closed 過走査の構造: 両側の r4 同調 interleave
      （merged 順序を保ちつつ極値更新時の交叉検査は
      維持するので closed は悪化しない）で HYB の fin
      情報を早期に作る、または first 側 fin 発火後の
      second 側走査を per-side r4 順で先読みする設計。
      ただし cap 掃引の単調性から中間点の存在は疑わしく、
      優先度は (c) 以降を下回る。
      【→ K2398 で決着: interleave-k walk（k r4 クラス毎の
      neg/pos 交互走査）は k=1 で単一順序として最良
      1,328,980（merged 比 −212,627 = −13.79%）で予想を
      上回ったが、per-group adaptive menu は全グループで
      全 interleave 変種を支配し ext5 = ext4 = 2,554,209
      不変（構成価値ゼロ）。closed 過走査の正体は phase-1
      depth（片側 closed 費の 84.2%/84.5%・closed ペアの
      79% で phase-1 単独が merged 閉鎖費を超過）で
      final 側再走査は約 16% に過ぎない。walk-family
      floor は 1,122,179（merged 比 −27.2%）】
  (c) K2389(c) から継続: 残りギャップ（per-pair oracle
      2,406,646 まで 147,563・early-brute 2,320,054 まで
      234,155）の d² 以外の a-priori ペア特徴。【→ K2392 で決着: a-priori pair特徴（g=gcd・wk=T_hi^lat bucket・nbd・d2精確・dcls=符号正規化変位クラス）の回収上限は44,761=30.3%で残り102,802=69.7%はD-content heterogeneity（ランタイム観測の領分）。dcls 2,509,448=4.86%が新最良sound構成（2,143グループ・median 26の過適合域は開示）・gが支配的特徴（32,025回収）・wkは微弱（9,957）。published early-brute oracle 2,320,054のBOTHペア無課金慣行も明確化（BOTH-inclusive下界2,389,748）】
  (d) K2389(d) から継続: split/hybrid walk の ONE 側への
      逆輸入（ONE 側 budget-B cap の per-(dm2,bucket)
      再フィット）。【→ K2392 で決着: ONE側budget-B capはK2387 part F以降per-groupメニュー候補として既に含まれており追加測定不要（subsumed）と確定】
