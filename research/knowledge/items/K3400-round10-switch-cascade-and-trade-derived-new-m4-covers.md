---
id: K3400
title: "Round10 トレード切替カスケード: round9新coverをsourceに800,000 Sp画像→17,112 valid switches→augmented外の新m4 cover11,524個。new1670差から得た2,955トレード適用でさらに162個＋closure12個、重複除外後の新規は計11,620個。明示m4 profileは合計528類で既知383を除き145新類（r9 76+gen2-only65+trade差由来4）。新11,620全件分割不能・Y0重なり27..73で新2cover/小トレードなし"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- second generation trade switching yields 11524 additional new m4 covers
- 17112 valid automorphic switches from 800000 symplectic images
- second generation adds 65 new-only graph profiles beyond known383 and round9 76
- trade differences among new covers yield 2955 trades and 174 new covers
- explicit m4 collinearity profiles total 528 with 145 new beyond known383
- all 11620 round10 new m4 covers besides round9 are unsplittable
relations:
- type: depends_on
  target: K3393
  note: "round9の新m4 1,670をsource catalogへ追加し、同じ2つのa24 trades/walk16で第2世代を800k samples探索。既知だけでなくround9新cover自身がsourceとして3,350 events/1,284 covers機能し、新profile65類を追加。round10のtrade差スキャンもround9新1670と既知27480の交差を全数計算"
- type: related
  target: K3399
  note: "round9新1670のうち164個が非対称m4と判明。本項の第2世代11,524を含む新11620は全件分割不能だが、自己同型分類はround9集合についてのみ完了しており、gen2の非対称個数は未分類"
- type: depends_on
  target: K3390
  note: "自己同形切替に用いた2つの明示a24トレード。round10の交差・差分解でも最小trade側は24で、a<24新証人は出なかった。既知a24 tradeのSp画像729種が差から現れる"
- type: related
  target: K3294
  note: "既知B疑似不変2cover≥8894の3 profilesとは別に、m4側ではあるが明示profileが528類・新145類へ拡大。ただし新しい2-coverは得られず、固定Y0拡張も未解決"
- type: related
  target: K3293
  note: "Y0-disjoint2coverが必要とするtrivial stabilizerを持つ非対称m4はK3399で存在証明済み。本項の新m4群はY0重なり27..73で非包含・非素、全件分割不能なので固定Y0解決にはまだ届かない"
artifacts:
- path: research/experiments/w37-switch-closure-round10-20261226/README.md
  role: source
  note: "root統合要約: 第2世代800k sweep台帳、147 profiles内訳、新65類、全11524分割UNSAT、complement-profile補正、profile/cover和集合"
- path: research/experiments/w37-switch-closure-round10-20261226/REPORT.md
  role: source
  note: "worker詳細報告: catalog再構築29150、全seed統計、source region、witness例、方法、限界"
- path: research/experiments/w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz
  role: certificate
  note: "第2世代の新規11524 masks=5762相補対、augmented29150外"
- path: research/experiments/w37-switch-closure-round10-20261226/output/gen2_profiles_all.jsonl.gz
  role: data
  note: "全11524 masksの個別skew-CN hist/status/overlap（相補非不変のため個別計算）"
- path: research/experiments/w37-switch-closure-round10-20261226/output/profile_gen2_summary.json
  role: certificate
  note: "147 classes=round9profile match76(9960 masks)+known383 match6(54)+NEW-ONLY65(1510 masks=755 pairs)。overlapY0 min27 max73, none0/100"
- path: research/experiments/w37-switch-closure-round10-20261226/output/split_gen2_result.json
  role: certificate
  note: "全11524 direct CaDiCaL195 exactly2of4 UNSAT、SAT0、elapsed46.15秒"
- path: research/experiments/w37-switch-closure-round10-20261226/output/gen2_all_verified_events.jsonl.gz
  role: data
  note: "17,112 verified switch events、bad0"
- path: research/experiments/w37-switch-closure-round10-20261226/output/gen2_canonical_pairs.jsonl.gz
  role: certificate
  note: "5762対のhex/SHA/直線/hist/status/overlap/seeds"
- path: research/experiments/w37-switch-closure-round10-20261226/root/split_summary_s28.json
  role: log
  note: "root独立検算: seed20261228新規1894全件loads4、CaDiCaL1894/1894 UNSAT、ovY027..73"
- path: research/experiments/w37-switch-closure-round10-20261226/output/profile_union.json
  role: certificate
  note: "明示profile528類、既知383、新145=r9 76+gen2-only65+newtrades追加2+extra12追加2"
- path: research/experiments/w37-switch-closure-round10-20261226/output/cover_union.json
  role: certificate
  note: "gen2 11524∪trade系のうちgen2外84+extra12=新11620、round9新1670と合わせ13,290"
- path: research/experiments/w37-newtrades-round10-20261226/README.md
  role: source
  note: "worker報告: 既知27480∪新1670の全交差、差の全成分分解、2955トレード適用、162新m4とclosure"
- path: research/experiments/w37-newtrades-round10-20261226/REPORT.md
  role: source
  note: "詳細表・方法・限界。final_summary.jsonにmachine-readable集計"
- path: research/experiments/w37-newtrades-round10-20261226/final_summary.json
  role: certificate
  note: "47,285,215交差、max176、s≥140全40,756対connected min24、2955 trades、12,930 events→162 covers、constant-load hit0"
- path: research/experiments/w37-newtrades-round10-20261226/outside174_masks.txt.gz
  role: certificate
  note: "trade差適用で得たbase162+closure extra12=174 masks（known27480∪round9 1670外）"
- path: research/experiments/w37-newtrades-round10-20261226/new162_profiles.json
  role: data
  note: "base162の個別profile/overlap。triangle1600修正済み。known-profile22/12類、r9-profile40/12類、UNSEEN100/29類"
- path: research/experiments/w37-newtrades-round10-20261226/root/ROOT_ADDENDUM.md
  role: source
  note: "root独立検証: base162全件loads4・162/162 UNSAT、ovY035..65、extra12 12件も全件loads4/UNSAT・8 profiles、profile/cover和集合"
- path: research/experiments/w37-newtrades-round10-20261226/root/split_summary_new162.json
  role: certificate
  note: "162/162 CaDiCaL UNSAT、ovY0 35..65 none100、UNSEEN100 covers29 profiles"
- path: research/experiments/w37-newtrades-round10-20261226/root/extra12_split_profiles.json
  role: certificate
  note: "closure extra12全件UNSAT、8 skew profiles、ovY0 44..56"
scope: "round10のrandom化第2世代switch800kと、round9新1670差からのtrade適用による新m4生成。カウントはrandom sample/observed内訳で全Sp軌道・全trade閉包の証明ではない。profile等号は同型を証明しない。skew-CN profileは相補で不変でないため全員個別profile化。新11620全件の分割不能はdirect CNF UNSATとroot検証。非対称性・stabilizerはgen2について未分類。新2cover・a<24 trade・固定Y0解決は未達。"
evidence: |
  **(1) 第2世代automorphic switching（800,000 samples）**
  round9のsource catalog既知27,480に新1,670を加えたaugmented **29,150**を再構築
  （全件wplane loads4再検証）。seeds20261227..20261234各100,000、walk16、
  両a24 trades両向きの計800,000 Sp画像を既知bitsetへ照合。
  ```
    valid switch events (all re-verified, bad0)       17,112
    events to outside augmented                       15,360
    events rediscovering known / round9              872 / 880
    distinct NEW gen2 masks                           11,524 (=5,762 complement pairs)
    distinct augmented masks rediscovered            1,236 (known544 + round9 692)
    source events from known / round9                13,762 / 3,350
    distinct sources known / round9                  2,790 / 1,284
    round9 -> outside augmented events               2,470
  ```
  trade1 10,650/trade2 6,462、orientation各8,556。新11,524はaugmentedと不交・
  補集合閉。round9新cover自身がsourceとして機能し、真の第2世代を生んだ。
  ```
    new gen2 skew-CN profile classes                     147
      round9 profile classes match (9,960 masks)          76
      known383 profile classes match (54 masks)            6
      NEW-ONLY beyond known383 ∪ round9 76 (1,510 masks)  65
  ```
  すなわち既知・round9に無い**新profileクラスが65類追加**（1,510 masks=755 pairs）。
  既知profileに一致する54新maskもcatalog外の新規coverだがhist等号は同型を主張しない。
  - **全11,524 masksへCaDiCaL195 direct exactly2of4: 11,524 UNSAT、SAT0、witness0**
    （200vars/3200clauses per cover、8 workers、46.15秒）。
  - Y0重なり min27/max73、47種、overlap100=0/overlap0=0。
  - root独立検算: seed20261228の新1,894全件loads4・1,894 UNSAT、ovY027..73。
  - workerのprofile classはtrue skew class。**skew-CN profileは相補で不変でない**
    （round9 pair0でcanonical/complement histが異なる）。round9 REPORTの
    「complements preserve profile」表現は誤りで、本項/round10 READMEで訂正。
    gen2は全mask個別にprofile化し、相補両員は同じstatus bucketに入るがclass idは
    異なり得る。round9のK3393数値1,670 masks/76 profiles/全件NEW-ONLYは個別計算で
    影響なし。

  **(2) 新1670の交差・差分解とtrade-switchカスケード**
  既知27,480と新1,670、および新同士の全交差を計算:
  ```
    new-known pairs  45,891,600    new-new pairs 1,393,615   total47,285,215
    max intersection s =176 both types;  s>176 pairs =0
    new-known s176=1670 (one source each), new-new s176=16
  ```
  s=200-a。s>176が無いので、既知/new1670間の直接差に側a<24のtradeはない。
  s≥150の全6,264対を二部交差graphで成分分解すると全て単一連結成分、サイズ24..50。
  さらにs=140..149の全34,492対も全て単一連結、サイズ51..60。
  **s≥140の全40,756対で成分サイズ最小は24、24未満0**。異なるtradeは2,955種
  （サイズ24..50; a24が729種、a28が10、a31が2等）。既知2つのa24代表とidentityで
  一致するものはなく、trade自体はrandom-walk images。
  これら全2,955 tradeをcatalog29,150の全coverへ適用:
  ```
    applicable events           12,930
    events producing outside     310
    distinct new m4 covers       162 (=81 complement pairs), loads4 verified
  ```
  root独立: base162全件loads4、全162 CaDiCaL UNSAT、ovY035..65 none100。
  base162 profiles53類=既知一致22/12類、round9一致40/12類、UNSEEN100/**29類**
  （known383∪r9 76外）。続けて同じtradeを162 frontierに適用するとwave1で
  新12 covers（6対）、wave2で飽和0。extra12はrootが全件loads4・全12 UNSAT・
  ovY044..56・8 profiles確認。合計**174 outside covers**。

  **(3) 独立発見の統合：新cover・新profileの現在量**
  `profile_union.json`は厳密skew-CN histで和集合を計算:
  ```
    explicit m4 cover profiles total           528
      known catalog                             383
      round9 NEW-ONLY                            76
      gen2-only beyond known∪r9                  65
      newtrades162 adds beyond known∪r9∪gen2      2
      extra12 adds further                         2
    NEW profiles beyond known                  145 (=76+65+2+2)
  ```
  `cover_union.json`: gen2 11,524; trade base162のうち78はgen2と重複、84はgen2外;
  extra12はgen2・base162と不交で12全部新規。よって既知・round9以外の
  round10新cover和集合は **11,524+84+12=11,620**。分割不能性:
  gen2全11,524 UNSAT、trade base162全UNSAT、extra12全UNSATなので、
  **新11,620全件が2つの2-coverへ分割不能**（exportされた各poolについてexact UNSAT）。
  round9の1,670と合わせ、round9–10で明示されたcatalog外新m4 coverは
  少なくとも **13,290個**、明示profileは528類（新145類）。

  **(4) 新しい2-cover・小トレードは得られず**
  全非零s=50/100/150候補（new-new61,128/34/34、new-known1,820,852/688/688、
  Y0関連s50等）を点別load一定か検査し、r=1,2,3のconstant intersectionは0。
  よって交差から新しい2cover/spread/3cover、C xor Y0型m4は出ていない。
  round9–10新cover群のY0重なりは27..73で100包含・0素なし。全新cover分割不能。
  a<24のtrade証人・非対称m4のgen2分類・固定Y0拡張は未達/未実行。
---

## 要約

Round9の新m4 cover1,670個をsourceへ追加し、同じa24トレード自己同形切替を
800,000画像で反復すると**17,112 valid switches、augmented外の新m4 cover11,524個**が
得られた。新集合は147 profile類で、既知383型にもround9 76型にも無い**新65類**を
含む。全11,524個direct CNF分割不能、Y0重なり27..73で非包含・非素。
独立にround9新1670の差から2,955トレードを抽出しcatalogへ適用して162個＋closure12個を
得たが、gen2との重複を除く新規統合は**11,620個**、明示profile合計**528類・新145類**。
全新coverは分割不能で、新しい2-cover・a<24トレード・固定Y0解決は未達。
詳細は [switch-closure README](../experiments/w37-switch-closure-round10-20261226/README.md) と
[newtrades README](../experiments/w37-newtrades-round10-20261226/README.md)。
