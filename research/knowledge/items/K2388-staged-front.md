---
id: K2388
title: "K2387次課題(b)(c)決着 STAGEFRONT: staged D点予算の測定（K2387(c)）はONE側が単調減少でfull walk 853,848に届かずNONE側もstaged-4=1,010,328が単位予算(G=24,B=24)=850,283に敗れる否定結果だが、閉鎖event censusでONE閉鎖の99.6%が1番目の未知側D点（平均5.02単位・event 5まで）・NONE閉鎖はevent 1で不可能・87.0%がevent 4までという新構造事実を確定・per-dm2適応（K2387(b)）は2,761,819=5.35%で出版最良2,848,753を86,934下回り・per-(dm2,d²bucket)適応は2,618,054=5.07%=230,699下回る新最良sound構成（dm2・d²ともa-priori）・STAGED-NORACLE命題でper-pair oracleは2,458,193で不変・early-brute per-pair oracle 2,369,779・per-position hindsight oracle 2,713,002——kit checks=4719084 failures=0・3回byte-identical・~22.6s/run・stdlibのみ・float不使用"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, coordinator]
aliases: [STAGEFRONT, STAGED-K, CLOSURE-EVENT-CENSUS, PER-DM2-ADAPTIVE, PER-DM2-BUCKET-ADAPTIVE, STAGED-NORACLE]
relations:
  - {type: extends, target: K2387, note: "次課題(b)(c)決着: (b) per-dm2 / per-(dm2,d²bucket)適応構成の実装と会計（2,761,819 / 2,618,054・出版最良2,848,753からの回収を定量）・(c) staged D点予算（1番目の未知側D点まで走査して閉鎖しなければ即brute）のk曲線測定（否定結果: 単位予算Bが優越）と閉鎖event census（ONE 99.6%がevent 1・平均5.02単位）"}
  - {type: depends_on, target: K2387, note: "kit（route_front.py）のparts A/A5/B/C/D/Eをverbatim再利用（全出版pin再現）・early-brute最良2,848,753とper-pair oracle 2,458,193を前提・下界として使用"}
  - {type: depends_on, target: K2384, note: "btest routing・符号分割sublist walk・BOTH-BINDER-EMPTY O(1)証明書・BAND-FINALを前提として使用"}
  - {type: related, target: K2381, note: "BAND-FINAL walk・probe list・GEN-THIGH equity law（staged walkの健全性はBAND-FINAL・closure・exhaustionの解決语义に依存）"}
  - {type: related, target: K2378, note: "pipeline2p/K-budget/l2p scan会計（scan16 per-pair費用の再導出とpin照合）"}
artifacts:
  - {path: research/experiments/n11-staged-front-0720z-20261215/scripts/stage_front.py, role: measurement, note: "K2387 kit verbatim + 追跡付きwalk（routed_walk_trace/band_walk_trace: per-eval累積費用）+ part F（staged-k曲線・(G,k) sweep・per-dm2適応・tightened oracle・閉鎖event census）+ part G（per-(dm2,d²bucket)適応・77グループ）・stdlibのみ・float不使用・決定論的"}
  - {path: research/experiments/n11-staged-front-0720z-20261215/output/stagefront-log.json, role: log, note: "STAGEFRONT_OK checks=4719084 failures=0・parts a/a5/bc/d/e/f・per-position rows（229・per-route staged-k/budget-B/scan16費用）・40 trace samples・per-dm2表（11値）・per-(dm2,bucket)表（77グループ）・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-staged-front-0720z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# staged D点予算と per-dm2 / per-(dm2, d²bucket) 適応 (STAGEFRONT)

K2387 次課題 (b)(c) の決着。測定は K2370/K2378/K2381/K2384/K2387
と同一の229合成局面（同一LCG・568,836ペア・126,518未解決）。
K2387 kit の parts A/A5/B/C/D/E を verbatim で再利用し
（全出版 pin 再現）、追跡付き walk と parts F/G を追加した。

## 命題

1. **CLOSURE-EVENT-CENSUS（computed・新構造事実）**: ONE 側
   sublist walk の閉鎖は **56,252/56,463 = 99.6% が event 1**
   （最初の未知側 D 点）で発生（平均 5.02 単位・282,536/56,252）・
   残り 211 件も event 2〜5 まで（event 5 超えの閉鎖なし）。
   NONE 側 full walk の閉鎖は **event 1 では不可能**（両側の
   極値確立が必要）で、event 2 が 12,226 件（53.2%）・
   **event 4 までで 87.0%**（20,013/22,999）・裾は event 31 まで。
   終端型: ONE = closed 56,463 / certified 5,665 / exhausted 861
   （band 6,526 = certified+exhausted と一致）・NONE = closed
   22,999 / certified 4,944 / exhausted 739。K2384 の
   シェル0閉鎖 93.6%（r4基準）よりも強い、D 点個数基準の
   集中度である。
2. **STAGED-K（computed・K2387(c)の決着は否定結果）**: 
   staged-k 規則（k 番目の D 点まで走査し解決しなければ
   即 brute・放棄は健全: brute は ground truth で未解決ペアに
   verdict を与えない）の k 曲線: **ONE は単調減少で full walk
   に届かない**（k=1: 1,006,827 → k=48: 854,554 → full:
   853,848）・NONE は k=4 で最小 1,010,328（full walk
   1,541,607 と brute 1,542,571 を下回る）が**単位予算
   (G=24,B=24)=850,283 に敗れる**。静的 (G,k) 最良は ONE
   (24,64)=837,496・NONE (24,6)=856,272・static staged 合計
   2,967,966・early-brute staged G0=24 は 2,959,398 で、
   いずれも出版最良 2,848,753 を下回らない。
   **結論: D 点個数予算は単位予算 B に優越される**
   （ONE は閉鎖が既に event 1 集中で walk が最小近傍・
   certified band ペアは BAND-FINAL が ev[k]+dm2 より安価・
   NONE は裾の長い閉鎖分布で B の連続打ち切りが有利）。
3. **PER-DM2-ADAPTIVE（computed・K2387(b)決着）**: dm2=|D|−2
   は位置内定数で a-priori 既知。dm2 値ごとに brute-all
   （btest 2単位を省いて全未解決ペアを brute）か btest +
   per-route 戦略（route brute / scan16+brute / staged-k /
   単位予算 B / full walk）を選ぶ構成の最適値は
   **2,761,819 = naive の5.35%**（出版最良 2,848,753 を
   86,934 下回る）。選択表: dm2 ≤ 10 は brute-all・ONE は
   B=24（dm2 22〜34）/ B=48（46）/ B=96（58〜83）/ B=64
   （95〜113）・NONE は brute（22）/ scan16+brute（34）/
   B=24（46〜58）/ B=96（71）/ k=6（83）/ B=128（95〜113）。
   本構成族は出版 early-brute 最良（G0=24, B1=64, B2=24）を
   特殊ケースとして含むため最適値 ≤ 2,848,753 が構成的に
   保証され機械検証済み。
4. **PER-DM2-BUCKET-ADAPTIVE（computed・新最良 sound 構成）**:
   a-priori ペア特徴 d²（バケット 4/8/16/32/64/128/∞）を
   加えた per-(dm2, bucket) 適応（77 グループ・中央値
   1,265 ペア・11 グループは <100 ペアだが全て brute-all の
   小 dm2 グループ）は **2,618,054 = naive の5.07%** で
   出版最良を 230,699（8.1%）下回る。全戦略が健全
   （brute / scan16+brute / staged-k / budget-B / full walk
   はいずれもペアを解決し取り落とさない）。
5. **STAGED-NORACLE（命題・手証明+機械検証）**: staged-k の
   per-pair コストは {closure cost = u, term cost = u,
   ev[k]+dm2 ≥ dm2} のいずれかで、budget-B は {u, B+dm2 ≥
   dm2} のいずれか。よって **どのペアでも
   min(staged, budget) ≥ min(dm2, u)** であり、per-pair
   oracle は拡張族 {brute, walk, scan16+brute, staged-k,
   budget-B} でも **published oracle3 = 2,458,193 = 4.76%
   （btest 常時支払い）と厳密に等しい**（機械検証・等号）。
   btest を per-pair に省ける early-brute 族の per-pair
   oracle は **2,369,779 = 4.59%**（新下界）。
6. **位置適応の飽和（computed）**: per-position hindsight
   oracle は 2,713,002 で、per-dm2 適応（2,761,819）は
   位置レベル適応の可回収分のうち 48,817 を残すのみ。
   per-(dm2,bucket) はペア特徴でこの hindsight 下界を
   95K さらに下回る（2,618,054 < 2,713,002）。per-pair
   oracle（btest 常時）までの残りは 159,861。

## 検証層

- parts A/A5/B/C/D/E verbatim で K2370/K2378/K2381/K2384/
  K2387 の全 pin 再現（level-1・brute・l2p scan・K-budget・
  routing・binder・帯統計・(G,B) sweep・early-brute・oracle）。
- part F 交叉検査: 追跡付き walk の probes/evals/bchecks/
  closed/certified/exhausted が出版の per-route walk 合計と
  完全一致・staged k=inf == full walk・per-pair scan16 合計が
  one/none cost_at_k[2] + unclosed_dm2_at_k[2] と一致・
  (G=10,B=64) ONE / (G=24,B=24) NONE を per-dm2 budgetB
  累積器から独立再現・early-brute G0=24 (B 64/24) route
  total 1,827,591 を再現・G0=inf は brute-only 残渣 9,118,357
  と一致・per-dm2 ≤ 出版 early-brute 最良・per-(dm2,bucket)
  ≤ per-dm2・per-position oracle ≤ per-dm2・tightened oracle ≤
  出版 oracle（等号・STAGED-NORACLE）・グループ計数 ==
  126,518。
- STAGEFRONT_OK checks=4,719,084 failures=0・3回実行
  byte-identical（run log sha256 74ab8741…・JSON beeca673…・
  stderr 空）・~22.6s/run・stdlib のみ・float 不使用（int +
  Fraction・表示用整数除算のみ）・乱数は開示済み固定 seed
  LCG のみ。

## grade と次課題

- grade: 命題1〜4・6は computed 完全測定（229合成局面・開示済み
  固定 seed LCG）。命題5は手証明（3行）+ 機械検証（等号）。
  **per-dm2 / per-(dm2,bucket) の選択表は本censusへの拟合値で
  あり普遍定数ではない**（dm2・d²は a-priori だが最適戦略の
  選択はcensus依存・大領域 df-pn 局面では walk 側がさらに有利に
  作用する方向のみ）。11グループの小グループ（<100 ペア）は
  全て brute-all を選ぶ小 dm2 グループで拟合の影響は小さい。
- 開示: **11×11空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn環境）は scheduled task のため
  到達不可。開発中に発見・修正したバグ 2件（測定値には
  影響なし・修正後に全値を測定し直し）: per_pos_oracle の
  nonlocal 忘れ（集計が更新されない）・F3 の min-over-v
  集計バグ（単一 dm2 グループのコストを選んでいた）。
- 意義: K2387 の「per-position (G,B) はギャップの一部を
  回収できるか」への定量回答（86,934 + 143,765 = 230,699
  回収・残り 159,861 は per-pair oracle まで）と、
  coordinator 実装に直結する a-priori 適応表
  （dm2 と d² だけで 5.07% まで下がる sound 構成）。
  staged-k は否定されたが閉鎖 event census は ONE 側
  walk の最小性（event 1 集中・平均 5.02 単位）を示す
  構造的事実として残る。
- 次課題:
  (a) 実 df-pn 探索局面での (dm2, d²bucket) 表の再フィット
      （mount 必須・K2387(a)/K2384(a)/K2381(a)/K2378(a) と
      統合）: dm2 分布の実測・s5 verdict cache との相互作用。
  (b) 残り 159,861 のギャップ: d² 以外の a-priori ペア特徴
      （例: ペア近傍の D 密度・ただし特徴計算コスト自体の
      会計が必要）で per-pair oracle に迫れるか。
  (c) NONE 側閉鎖の event 構造（event 1 不可能・87% ≤ 4）を
      使った両側符号分割 sublist walk（ONE 側の符号分割の
      NONE 版・probe 約半減の可能性・閉鎖検査は両側の
      極値更新時に実行）の設計と測定。【→ K2389 で決着: blanket置換は否定（SS-NF 2,253,473 vs merged 1,541,607・certified +123.7%が支配的）だがメニュー追加として per-(dm2,bucket) 2,618,054→2,561,658=4.96%（新最良sound構成）・per-pair oracle 2,458,193→2,406,976】
  (d) early-brute per-pair oracle 2,369,779 との残り
      248,275 のギャップ構造（btest 省略可能ペアの特徴）。
