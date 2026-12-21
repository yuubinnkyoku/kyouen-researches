---
id: K2387
title: "K2384 hybrid残渣会計の訂正とroute-front適応構成 ROUTEFRONT: K16窓scanは空帯非divertペア5,659件を未閉鎖のまま残すため出版hybrid 3,169,680（naiveの6.15%『新最良』）は不全でsound値3,446,840がguarded K16 3,441,683を下回らず主張撤回（定理・他全pinは不変）・front(16)=ONE直接sublist walk+NONE scanで3,026,101=5.86%・適応(G,B)戦略sweep（guarded dm2閾値G+walk予算B+超過時brute fallback）でONE 726,685(G=10,B=64)・NONE 850,283(G=24,B=24)・early-brute閾値G0=24で2,848,753=5.52%=guarded K16を17.1%下回る新最良sound構成・per-pair oracle 2,458,193・level-1順序census（binder前倒しは逆効果・REJECT_BOTH verdict列はゼロ追加コスト）——K2384 次課題 (b)(c) 決着"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator]
aliases: [ROUTEFRONT, HYBRID-SOUNDNESS-AUDIT, FRONT-CONFIG, GUARDED-BUDGET-SWEEP, EARLY-BRUTE, ORDERING-CENSUS]
relations:
  - {type: refutes, target: K2384, note: "K2384命題7のbinder-diverted pipeline2p K16 hybrid 3,169,680=naiveの6.15%『出版最良guarded K16を7.9%下回る新最良測定構成』の主張を撤回: 残渣項unres_nonempty*dm2は空帯の非divert（ONE/NONEルート）ペアのうちK16窓scanで閉鎖しない5,659件のbruteを数えていない。sound残渣bruteは1,038,235（ONE 581,202+NONE 457,033）で761,075でなく、sound hybrid=3,446,840>guarded K16 3,441,683。hybrid_sound曲線は全K 4/8/16/32/64/128/fullでguarded16を下回らない。K2384の定理（LAT-NONPOS/BOTH-BINDER-EMPTY/COR-LAM0-NOBINDER）・ルーティングcensus・routed pipeline 3,669,653・残渣walk 139.4/ペア・crossover dm2≈139・その他全pinは影響を受けない（これらは未解決ペアを取り落とさない構成）"}
  - {type: extends, target: K2384, note: "次課題(b)(c)決着: (b) REJECT_BOTH verdict列（34,847）はmidrow/blocker後のbtest段階がそのまま統合で追加コストゼロ・binder前倒し（blocker前/g≥2 midrow前）は1,744,266/1,653,850 vs 現行1,274,198で逆効果と測定・(c) binder陽性ONEペアは窓scanをスキップして直接sublist walkを起動するfront構成 front(16)=3,026,101=naiveの5.86%（guarded K16を12.1%下回る）"}
  - {type: depends_on, target: K2384, note: "GEN-THIGH equity law・btest routing・符号分割sublist walk・BOTH-BINDER-EMPTY O(1)証明書を前提として使用"}
  - {type: depends_on, target: K2378, note: "pipeline2p/K-budget/l2p scan会計とpin・窓scanのcloses-at-K基準（closed∧closed_in_window∧probes_close≤K）を前提として使用"}
  - {type: related, target: K2381, note: "BAND-FINAL walk・probe list・残渣walk 181.2/ペアとの対比。front/適応構成の残渣側はwalk 139.4/ペアの更なる組織化"}
artifacts:
  - {path: research/experiments/n11-route-front-0705z-20261215/scripts/route_front.py, role: measurement, note: "K2384 kit（binder_routing.py）のA/A5/B/C/Dをverbatim再利用しpart E（hybrid健全性audit・front曲線・(G,B) sweep・early-brute・oracle・順序census）を追加。ROUTEFRONT_OK checks=4352376 failures=0・3回byte-identical・~19.5s/run・stdlibのみ・float不使用（表示用の整数除算を除く）"}
  - {path: research/experiments/n11-route-front-0705z-20261215/output/routefront-log.json, role: log, note: "part_a/a5/bc/d/e・per-position rows・40サンプル・per-route (dm2, walk-units) ヒストグラム（ONE 1,111エントリ・NONE 2,122・BOTH 10）"}
  - {path: research/experiments/n11-route-front-0705z-20261215/README.md, role: documentation, note: "訂正の内容・front/適応構成の会計・開示（(G,B)最適値はcensus依存の測定値であり普遍定数でない）"}
---

# K2384 hybrid残渣会計の訂正とroute-front適応構成 (ROUTEFRONT)

K2384 次課題 (b)(c) の決着と、K2384 が「新最良測定構成」として
出版した binder-diverted pipeline2p K16 hybrid の会計エラーの
訂正。測定は K2370/K2378/K2381/K2384 と同一の229合成局面
（同一LCG・568,836ペア・126,518未解決）。

## 命題

1. **HYBRID-SOUNDNESS-AUDIT（computed・per-pair完全監査）**:
   K16窓scan（K2378のcloses-at-K基準: closed ∧
   closed_in_window ∧ probes_close ≤ K）は空帯の非divert
   ペアをK=16で**5,659件**閉鎖できずに残す（曲線
   [50043, 17607, 5659, 2016, 444, 10, 0] at K=4/8/16/32/
   64/128/full・full=0は全空帯ペアが窓scanで閉鎖すること
   の確認）。K2384 hybridの残渣項は非空帯12,209ペアのbrute
   （761,075）しか払っていないため、この5,659件が未解決の
   まま残る**不全なpipeline**である。sound残渣bruteは
   1,038,235（ONE 581,202 + NONE 457,033）。**sound hybrid
   = 3,446,840 は guarded K16 3,441,683 を5,157だけ下回れ
   ず、K2384の「新最良」主張は撤回**（hybrid_sound曲線は
   全Kでguarded16不成立）。K2384の定理・その他全pinは
   不変（routed pipeline 3,669,653 はwalkで全ペアを解決し
   不全でない）。監査はper-pairで実施し、per-route閉鎖計数
   が出版closed_at_k曲線[52552, 94988, 108236, 112205,
   113860, 114299, 114309]を各Kで厳密分解することを検証。
2. **FRONT-CONFIG（computed・K2384次課題(c)）**: BOTH=O(1)
   BOTH-BINDER-EMPTY証明書・ONE=窓scanスキップで直接符号分割
   sublist walk（K2384で全ONEペアの閉鎖・端点がbruteと
   全例一致検証済み・本kitも再検証）・NONE=K切窓scan+未閉鎖
   全ペア（空帯含む）brute。front(K) =
   [3572087, 3133246, **3026101**, 3084345, 3241397, 3374668,
   3392455]。**front(16) = 3,026,101 = naiveの5.86%・guarded
   K16を12.1%下回る**（固定K構成のcensus最良・最小値はK=16）。
3. **GUARDED-BUDGET-SWEEP（computed・coordinator向け適応
   ルール）**: per-route (dm2, walk単位) ヒストグラムから
   (G, B) グリッドを完全走査。guarded（dm2 ≤ G は walk前に
   brute・dm2は事前既知なのでa-priori健全）+ budgeted
   （walkがB単位を超えたら放棄してbrute・bruteはground
   truthなので健全）。**ONE最良 726,685 (G=10, B=64)** vs
   full walk 853,848 / scan16+brute 1,274,587 / brute
   4,598,105。**NONE最良 850,283 (G=24, B=24)** vs
   scan16+brute 898,055 / full walk 1,541,607 / brute
   1,542,571。静的per-route最良構成 2,851,166 = 5.53%。
4. **EARLY-BRUTE（computed）**: 未解決ペアはbtest 2単位を
   払う前に dm2 ≤ G0 なら直接brute（btest不要・bruteは
   route決定より強い解決）。**G0=24, B1=64, B2=24 で
   2,848,753 = naiveの5.52%・guarded K16を17.1%下回る
   新最良sound構成**（G0曲線: G=0で1,883,199→G=24で
   1,827,591(route側)・G=infでbrute-only残渣9,118,357）。
5. **ORACLE（computed・下界）**: btest常時支払いファミリー
   （brute / full walk / scan16+brute のper-pair最小）は
   2,458,193 = 4.76%（ONE 606,178・NONE 577,817+btest）。
   静的構成はこれを下回れないことを検証（2,851,166 ≥
   2,458,193 ✓）。early-bruteファミリーは小dm2ペアでbtest
   を省くためこのoracleを合法的に下回り得る。
6. **ORDERING-CENSUS（computed・K2384次課題(b)）**: verdict
   列 census: REJ_MIDROW 189,826 / REJ_BLOCKER 235,034 /
   AVAIL_UNIT 17,458 / REJECT_BOTH 34,847 / ONE 62,989 /
   NONE 28,682。REJECT_BOTH列はmidrow/blocker後のbtest段階
   として追加コストゼロで統合済み。binder前倒しは逆効果
   （binder-before-blocker g=1: 1,744,266・binder-before-
   midrow g≥2: 1,653,850 vs 現行 1,274,198 = tests +
   2×未解決）。カテゴリcensus: g=1非unit 334,019ペア（blocker
   平均2.29テスト）・g≥2 217,359ペア（midrow平均1.18）・
   未解決はg=1 98,985 + g≥2 27,533・BOTHはg=1 23,690 +
   g≥2 11,157。
7. **検証層**: K2370/K2378/K2381/K2384の全pinをparts
   A/A5/B/C/D（verbatim）で再現。part Eの交叉検査: per-route
   閉鎖計数がclosed_at_kを各Kで厳密分解・ヒストグラムの
   計数/単位和/dm2和がpart Dのwalk合計とpipeline1残渣
   （9,118,357）に一致・sweep端点がfull walk（853,848/
   1,541,607）とbrute（4,598,105/1,542,571）に一致・
   静的最良構成 ≥ per-pair oracle。

## gradeと次課題

- grade: 命題1-6はcomputed完全測定（229合成局面・開示済み
  固定seed LCG・決定的構造化順序）。**K2384 hybridの訂正は
  会計の不全発見であり、いかなる数学定理の撤回でもない**
  （K2384の定理群・census・他の測定は全て再現・不変）。
  ROUTEFRONT_OK checks=4,352,376 failures=0・3回実行
  byte-identical（run log sha256 ed30d1c2…・JSON
  132ba52e…・stderr空）・~19.5s/run・stdlibのみ・float
  不使用（表示用整数除算を除く）・乱数は開示済み固定seed
  LCGのみ。
- 開示: **(G, B) および G0 の最適値はこのcensus（|D| ≤ 115・
  平均dm2 62.3・229合成局面）での測定値であり普遍定数では
  ない**。大領域df-pn探索局面（dm2 > 139・K2384 crossover）
  ではwalk側がさらに有利になる方向にのみ作用する。front
  構成のONE側（sublist walkで全ONEペア解決）はcensus非依存
  に健全。early-bruteのbtest省略は証明書を弱めない（brute
  はground truth）。
- **11×11空盤は UNKNOWN（不変）**・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・慣例開示）・
  mount（bank/ledger/df-pn環境）はscheduled taskのため
  到達不可。
- 次課題:
  (a) 実 df-pn 探索局面での測定（mount 必須・K2384(a)/
      K2381(a)/K2378(a) と統合）: dm2分布の実測で
      (G, B, G0) を再最適化・s5 verdict cache との相互作用。
  (b) (G, B) を位置ごと（dm2分布事前計算）に適応させる
      構成の実装と会計: per-position (G, B) は本censusでも
      per-pair oracle（2,458,193）とのギャップ
      （2,851,166−2,458,193=392,973）の一部を回収できるか。【→ K2388 で決着: per-dm2 2,761,819・per-(dm2,d²bucket) 2,618,054 で 230,699 を回収・残り 159,861 は per-pair oracle まで】
  (c) ONE 側 sublist walk の予算Bの内部構造: シェル0閉鎖
      93.6%を利用した「1本目の未知側D点まで走査して閉鎖
      しなければ即brute」という段階的予算の測定。【→ K2388 で決着: 否定結果（ONE staged-k は単調減少で full walk に届かず・NONE staged-4 も単位予算 (G=24,B=24) に敗れる）・閉鎖 event census（ONE 閉鎖の 99.6% が event 1・平均 5.02 単位）を確定】
  (d) early-brute G0 と s5 verdict cache の相互作用
      （mount 必須）: 小dm2ペアのbrute結果のcache共有。
