---
id: K2389
title: "K2388次課題(c)決着 SPLITWALK: NONE側符号分割sublist walk（probe listをB符号でpos/neg分割・SS-NF=neg側の最初の極値まで走査→pos側閉鎖/証明まで→neg再開・SS-PF対称・閉鎖は走査極値の単調性（hi単調増・lo単調減）でmerged walkと同一の健全性論法・BAND-FINAL証明はper-side suffix boundでmergedよりtighter）を設計・測定——blanket置換は否定結果（SS-NF 2,253,473/SS-PF 2,281,690 vs merged 1,541,607で46-48%悪化・merged-exhausted 739ペアは全てsplit側で早期証明されexhausted消滅・per merged term typeでclosed 406,255→360,361=−11.3%・exhausted 402,256→254,124=−36.8%だがcertified 733,096→1,638,988=+123.7%が支配的・「probe半減」仮説は総計では偽）・メニュー追加（split walk + budget-B cap・hindsight minはoracle専用でconfigから除外）としてはper-dm2 2,761,819→2,712,834・per-(dm2,d²bucket) 2,618,054→**2,561,658=naiveの4.96%=新最良sound構成**（150ルート選択中35がsplit戦略: split_nf_walk 12・Bnf=16..96 17・Bpf=24..64 5・split_pf_walk 1）・per-pair oracle 2,458,193→2,406,976・early-brute oracle 2,369,779→2,320,339（STAGED-NORACLE不変量はstaged/budget族限定なので矛盾せずoracle族が真に拡大）——kit SPLITWALK_OK checks=4891187 failures=0・3回byte-identical・~55s/run・stdlibのみ・float不使用"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator]
aliases: [SPLITWALK, SS-NF, SS-PF, SIGN-SPLIT-NONE-WALK, PER-DM2-BUCKET-EXTENDED]
relations:
  - {type: extends, target: K2388, note: "次課題(c)決着: NONE側符号分割sublist walkの設計と測定。blanket置換は否定だがメニュー追加としてper-(dm2,bucket) 2,618,054→2,561,658（新最良sound構成）・oracle 2,458,193→2,406,976"}
  - {type: depends_on, target: K2388, note: "kit（stage_front.py）のparts A/A5/B/C/D/E/Fをverbatim再利用（全出版pin再現・part Fの4,719,084 checks含む）・per-dm2/per-(dm2,bucket)会計構造とoracle定義を前提として使用"}
  - {type: depends_on, target: K2384, note: "btest routing・符号分割sublist walk（ONE側）・BAND-FINAL定理（本kitのper-side suffix boundはその拡張）"}
  - {type: related, target: K2381, note: "BAND-FINAL早期打ち切り・probe list構造（r4順・suffix配列）"}
artifacts:
  - {path: research/experiments/n11-split-walk-0745z-20261215/scripts/split_walk.py, role: measurement, note: "K2388 kit verbatim + part H（SPLIT_MEMO・split_lists・split_walk_trace・part_h）・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/n11-split-walk-0745z-20261215/output/splitwalk-log.json, role: log, note: "SPLITWALK_OK checks=4891187 failures=0・parts a/a5/bc/d/e/f/h・walk比較・term type別費用・census・per-dm2/per-db baseline+extended config表（戦略名入り）・oracles・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-split-walk-0745z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# NONE 側符号分割 sublist walk (SPLITWALK)

K2388 次課題 (c) の決着。測定は K2370/K2378/K2381/K2384/
K2387/K2388 と同一の 229 合成局面（同一 LCG・568,836 ペア・
126,518 未解決）。K2388 kit の parts A〜F を verbatim で再利用
（全出版 pin 再現）し、part H を追加した。

## 設計

probe list を B の符号で pos（B>0・hi 側）と neg（B<0・lo 側）
に分割（両方とも同一 (r4, ux, uy) 順・per-side suffix max|B|
配列付き）。**SS-NF**: neg sublist を最初の lo 極値確立まで
（または側枯渇まで）走査 → pos sublist を閉鎖/証明まで走査 →
必要なら neg を再開。**SS-PF** は対称。閉鎖検査は両側の極値
更新時に実行。健全性は merged walk と同一の単調性論法
（走査済み pos probe 上の running hi は単調増・neg 上の
running lo は単調減 ⟹ running 極値の交叉は帯空を証明）。
BAND-FINAL 型証明は per-side suffix bound（hi final ⟺ pos
残りなし or 4·hi[0]·sufB_pos[ip] ≤ a4min_pos·hi[1]・a4min_pos =
次の残り pos r4 − d2）で merged の global suffix bound より
tighter。全終端型がペアを解決（閉鎖 = 空帯 blocker 証明書・
certified = 帯端点の早期確定・両側枯渇時は必ず certified が
先に発火するため exhausted は発生しない）。

## 命題

1. **SOUNDNESS（機械検証・全 NONE 28,682 ペア×2 変種）**:
   split walk の解決は merged walk と完全一致（閉鎖フラグ一致・
   非閉鎖ペアの最終 hi/lo 等価・閉鎖ペアの証明書は独立 O(1)
   blocker 検証で認証・終端型は closed/certified のみ）。merged
   の exhausted 739 ペアは全て split 側で早期証明
   （certified 4,944+739 = 5,683）。
2. **BLANKET 置換は否定（正直な否定結果）**: SS-NF 合計
   2,253,473・SS-PF 2,281,690 vs merged 1,541,607（46-48% 悪化）。
   per-pair census（NF）: 勝ち 15,582 / 引き分け 4,376 / 負け
   8,724。per merged term type（NF）: **closed 406,255 →
   360,361（−11.3%）・exhausted 402,256 → 254,124（−36.8%）だが
   certified 733,096 → 1,638,988（+123.7%）が支配的**。原因:
   merged の global suffix bound は両側が同時に r4 を進める
   ため早期に発火するが、split の phase-1 prefix は他側の
   bound を弱めたまま残すため certified ペアでは両側を
   走査し尽くすまで証明が遅れる。「probe 半減」仮説は
   総計では偽（closed ペアでは真）。
3. **MENU ENTRY としては改善（computed）**: split walk と
   その budget-B cap（Bnf/Bpf・全て固定実行可能戦略・hindsight
   min（u_best・budgetB_best）は config メニューから除外し
   oracle 専用）を a-priori 適応メニューに追加すると:
   per-dm2 2,761,819 → 2,712,834（−48,985）・
   **per-(dm2, d²bucket) 2,618,054 → 2,561,658 = naive の
   4.96%（−56,396・新最良 sound 構成）**。150 のルートレベル戦略選択
   （154 スロット中）のうち 35 が split 系（split_nf_walk 12・Bnf=16..96 17・
   Bpf=24..64 5・split_pf_walk 1）。extended ≤ baseline は
   メニュー単調性から構成的に保証され機械検証済み。
4. **ORACLE 更新（computed）**: per-pair oracle（btest 常時）
   2,458,193 → **2,406,976**（−51,217）・early-brute per-pair
   oracle 2,369,779 → **2,320,339**（−49,440）。K2388 の
   STAGED-NORACLE 命題（per-pair oracle = 2,458,193 不変）は
   staged/budget 族の不変量であり本結果と矛盾しない
   （split walk は単一ペアで merged walk より安くなり得る
   ため族が真に拡大した）。

## 検証層

- parts A〜F verbatim で全出版 pin 再現（part F の
  checks=4,719,084 含む）。
- part H pins: NONE 28,682・merged 合計 1,541,607（出版 fw
  probes+evals+bchecks と一致）・staged-k inf == full walk・
  per-dm2 baseline == 2,761,819・per-(dm2,bucket) baseline ==
  2,618,054・tightened oracle == 2,458,193・early-brute
  oracle == 2,369,779（全て part F と一致）・extended ≤
  baseline（両 config・両 oracle）。
- SPLITWALK_OK checks=4,891,187 failures=0・3 回実行
  byte-identical（run log sha256 ac465cf5…・JSON aa938465…・
  stderr 空）・~55 s/run・stdlib のみ・float 不使用・乱数は
  開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題1・2・3・4 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。設計の健全性は機械検証
  （全ペアの解決一致 + 証明書の独立 O(1) 検証）。
  **per-group 戦略表は census への拟合値であり普遍定数では
  ない**（dm2・d²は a-priori だが最適選択は census 依存・
  大領域 df-pn 局面では walk 側がさらに有利に作用する
  方向のみ）。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。開発はプロトタイプ（h_proto.py・非出版）で
  方式確認後に kit 化。プロトタイプ段階の設計バグなし
  （term 型の不一致は仕様（exhausted→certified 格上げ）と
  判明し検証を解決一致ベースに修正）。
- 意義: K2388 の「probe 約半減の可能性」への定量回答
  （blanket では偽・closed ペアでは −11.3%・exhausted では
  −36.8%・certified では +123.7%）、coordinator 実装に直結する a-priori 拡張メニューと新最良 sound 構成
  2,561,658 = 4.96%、および oracle 下界の更新
  （2,406,976 / 2,320,339）。
- 次課題:
  (a) 実 df-pn 探索局面での拡張表の再フィット（mount 必須・
      K2388(a)/K2387(a)/K2384(a)/K2381(a)/K2378(a) と統合）。
  (b) certified ペアでの逆転（+123.7%）の構造: phase-1 の
      停止点を「最初の極値」から per-side bound の発火点
      まで伸ばす（または両側を r4 同調で進めつつ閉鎖だけ
      符号分割する）hybrid 設計で certified 損失を回収できる
      か。閉鎖検査のタイミングは維持。【→ K2390 で決着: certified は回収（733,096→571,475=merged比−22.0%）だが closed 406,255→1,051,558=+158.8% の構造的代償で blanket は merged 未達（HYB-NF 1,869,703）・cap 掃引（C∈{8..96}）は全 C で uncapped に敗れ fin 伸ばし切りが Pareto 優越・第2設計 tight-merged（merged 順序維持 + per-side 認証）は −595=−0.04% に留まる。メニュー追加として per-(dm2,bucket) 2,561,658→2,554,209=4.95%（新最良 sound 構成）・per-pair oracle 2,406,976→2,406,646・early-brute 2,320,339→2,320,054】
  (c) K2388(b) から継続: 残りギャップ（per-pair oracle
      2,406,976 まで 154,682・early-brute 2,320,339 まで
      241,319）の d² 以外の a-priori ペア特徴。
  (d) split walk の ONE 側への逆輸入（ONE 側は既に符号分割
      済みだが budget-B cap の最適値を per-(dm2,bucket) で
      再フィット）。
