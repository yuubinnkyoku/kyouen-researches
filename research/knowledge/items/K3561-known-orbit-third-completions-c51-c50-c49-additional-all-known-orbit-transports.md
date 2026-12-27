---
id: K3561
title: "Known-orbit recombination below overlap52: BOTH少なくとも片側nonliteralのc51全29,175 cores（INF29,159+OPT16）、c50全45,996（INF45,939+OPT57）、c49全74,432（INF74,413+OPT19）をCP-SAT exact列挙。追加はc51 16件(5literal+11outside sampled)、c50 57件(3literal+54outside)、c49 occurrences19=unique18(2literal+16outside)→合計unique outside-sampled known-orbit transports81件、全てprofile H_A。Tracked spwalkはc51 11/11・c50 54/54・c49 16/16 hit known1428（steps331..658868）→全て既知Sp-orbit transports、new orbit/asymmetric0"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- known-orbit third completion overlap51 50 49 all known orbit
- eighty-one new explicit H_A known-orbit covers transports
- orbit recombination saturation down to overlap49
relations:
- type: extends
  target: K3558
  note: "K3558 c>=53 endpoints only, c52 extras37=7literal+30outside(H_A20+Y0_type10).本項 c51-49 extensions: additional unique outside-sampled81件全てH_A・spwalk known1428 hits、新orbitなし"
- type: depends_on
  target: K3550
  note: "Third-completion core methods・known10080/orbit39000/spwalk same framework. c51-49でknown-orbit transportsがsampled外にも更に81件得られる"
- type: related
  target: K3290
  note: "Known Sp orbit background; spwalk positive hits known1428 only positive membership,未hitはnew orbit主張しない"
- type: related
  target: K3554
  note: "Single exchange sides globally no2cover contains. 本項はknown-orbit covers recombination third completionsの負の新orbit探索; all known orbit transports"
artifacts:
- path: research/experiments/w37-orbit-exit-low-round35-20261227/root_lower_overlap_summary.json
  role: certificate
  note: "Root parsed exact c51/c50/c49 cores status by source OO/OK, OPT cores16/57/19 each exactly1 additional solution; additional occurrences/unique/classification; outside candidate counts11/54/16; spwalk allhit/profile H_A/steps medians/sources/walls"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/REPORT.md
  role: source
  note: "Final worker detailed report: exact counts, pair filters raw histogram minus both-literal OK72/80/68, residual model/limits no UNKNOWN, profiles allH_A noH_B/Y0_type, spwalk81/81, c49 duplicate, extraction assertion fix, scopes"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/summary.json
  role: certificate
  note: "Compact worker machine summary incl by overlap rawOO/rawOK/dropped bothliteral/solved/status/additional/outside unique/spwalk hits/steps/duplicate and verified statuses"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/independent_verification.json
  role: certificate
  note: "Independent verify_low35.py verifiedtrue: replay all149603 records, clean-room geometry, scan files byteidentical round34, c51/50/49 counts, all outside H_A/nonB, spwalk hits81/81 no misses, duplicate mask c49"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/verify_low35.py
  role: verifier
  note: "Independent replay of raw records and compact summaries"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/all_additional_occurrences.tsv
  role: data
  note: "All92 additional occurrences flattened: overlap/pair/source/mask hash/classification/profile"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/outside_candidates_membership.tsv
  role: data
  note: "All81 unique outside-sampled candidates with spwalk hit steps/profile H_A/terminal known1428 membership"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c51_all_additional.json
  role: certificate
  note: "c51 16 occurrences=16 unique covers:5literal known10080+11outside sampled; full masks/profiles/checks"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c51_outside_candidates.json
  role: data
  note: "11 outside c51 candidates full hex/mask/sha256/profileH_A/skew pairs/B diagnostics"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/spwalk_membership_c51.json
  role: certificate
  note: "11/11 hit known1428 allhit true, misses0, steps331..465628 median58548, wall.932s cap5M seed180302 threads16, sourcesOK1 OO10, terminal valid/load2/known1428 true"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c50_all_additional.json
  role: certificate
  note: "c50 57 occurrences=57 unique:3literal+54outside sampled; full masks/profiles/checks"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c50_outside_candidates.json
  role: data
  note: "54 outside c50 candidates full hex/mask/sha256/profileH_A/skew pairs/B diagnostics"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/spwalk_membership_c50.json
  role: certificate
  note: "54/54 hit known1428 steps1303..658868 median89592 wall.375s, sourcesOK14 OO40, allH_A, terminal checks true"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c49_all_additional.json
  role: certificate
  note: "c49 occurrences19=unique18 covers:2literal+17 outside occurrences=16 unique outside candidates (one duplicate occurrence), full masks/profiles/checks"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/c49_outside_candidates.json
  role: data
  note: "16 unique outside c49 candidates full hex/mask/sha256/profileH_A/skew pairs/B diagnostics"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/spwalk_membership_c49.json
  role: certificate
  note: "16/16 hit known1428 steps2729..291497 median102141 wall.292s, sourcesOK6 OO10, allH_A, terminal checks true"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/solve_cores_orbit.py
  role: solver
  note: "Exact residual CP-SAT third-completion enumerator copying round34 model, endpoints excluded, per-core solutions/meta"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/extract_multi.py
  role: verifier
  note: "Extracts all additional completions, dedup, validates manual/matrix/residual loads, profiles, B diagnostics; initial assertion wrongly required extra disjoint endpoints fixed to X!=Rs,Rt"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/finalize_spwalk_multi.py
  role: verifier
  note: "Checks spwalk hits/terminal masks known1428/profile classification and writes membership JSON"
- path: research/experiments/w37-orbit-exit-low-round35-20261227/scan_hist.tsv
  role: data
  note: "Known-orbit39000 vs literal10080 full overlap histogram reused from round34"
scope: "Known-orbit sample orbit39000 occurrences vs literal known10080, pairs BOTH with at least one nonliteral source. Exact CP-SAT residual enums c51,c50,c49 only; all solved statuses INF or OPTIMAL each with1 additional (no timeout observed). Outside-sampled candidates all H_A and spwalk-positive known1428 => known Sp-orbit transports, not new orbit/asymmetric. c48以下・other pairs未検査, DRAT未export, Y0/new2cover orbit未解決。"
evidence: |
  **(1) Extension below overlap52**
  K3558のround34 model・same orbit39000/literal inputsをtracked scriptsから再構成。
  Residual third-completion CP-SAT endpoints2除外、enumeration complete各OPTIMAL。
  ```
    c   cores   OO:INF/OPT   OK:INF/OPT    total INF/OPT   OPT cores each extras
    51  29175   19224/10      9935/6        29159/16        16×1 =16 occurrences
    50  45996   30491/40      15448/17      45939/57        57×1 =57 occurrences
    49  74432   49323/11      25090/8       74413/19        19×1 =19 occurrences
  ```
  c51–49合計cores**149,603**、INFEASIBLE **149,511**（29,159+45,939+74,413）。
  OPTIMAL16+57+19=92 cores（各exact1追加solution）。UNKNOWN/timeoutなし。
  c51 wall88.7秒、c50 wall135.9秒、c49 wall226.6秒、16workers。
  Model same load2 residual100−c candidates, endpoints excluded。
  
  **(2) Additional covers classification**
  ```
    c    occ  unique  literal known10080  outside sampled (occurrences/unique)
    51    16    16       5                   11 /11
    50    57    57       3                   54 /54
    49    19    18       2                   17 /16（one outside cover duplicate occurrence）
    合計  92    91      10                   82 occurrences /81 unique
  ```
  Outside-sampled candidates unique合計 **11+54+16=81 covers**、
  all **profile H_A** exact `{0:2356,1:1664,2:456,3:72,4:2}`、all non-B-fixed。
  c52で見つかったY0_type型10件はc51以下additionalには現れず、今回81件は全H_A。
  各candidate full hex/mask/SHA256/profile/skew pairs/B diagnosticsはtracked JSON。
  Sources outside: c51 OK1+OO10、c50 OK14+OO40、c49 OK6+OO10。
  
  **(3) Tracked spwalk membership all positive known orbit**
  Round34 compiled tracked spwalk + tracked transvections.bin + known1428_hex:
  - c51：**11/11 hit** known1428、steps331–465,628（median58,548）、wall0.932秒
  - c50：**54/54 hit**、steps1,303–658,868（median89,592）、wall0.375秒
  - c49：**16/16 hit known1428**、steps2,729–291,497（median102,141）、wall0.292秒
  All cap5,000,000 positive hits、terminal masks valid size100/load2/in tracked known1428。
  合計**81/81 positive hits**。⇒ これらも全て**既知Sp orbit transports**、
  new orbit/新profile/asymmetric/trivial-stabilizer coverではない。
  Misses0（positive membershipのみ主張、未hitをnewと主張しない）。
  Independent verifier `verified:true`：全149,603 raw records再play、再生成scan
  files tracked round34とbyteidentical、status/extras/outside profiles/spwalk
  81/81/no misses/duplicate c49を再確認。Per-core cap5秒だがmax elapsed
  c51.336秒/c50.112秒/c49.106秒、limit_hit=false/UNKNOWN0。Solved pairsはraw
  histogramからboth-literal OK pairs（c51:72,c50:80,c49:68）を除外。
  c49 duplicate mask prefix400920a2…がOK[7233,649]とOO[2364,7233]の2coresから。
  
  **(4) 意味・限界**
  Known-orbit high-overlap recombinationはc≥53 endpoints only、c52追加37件
  （7literal+30 outside）、c51追加16（5literal+11outside）、c50 57（3literal+54outside）、
  c49 unique18（2literal+16outside）。Overlapが下がるとadditionalは非単調に増えるが、
  見つかったoutside-sampled covers全81件（c52の30件を合わせるとunique known-orbit
  transports outside sampled49069は**111件**）がspwalk known1428 positive。
  New orbit/asymmetric cover0のまま。
  Extraction初期assertは「extra completionはendpoint residualsとlinewise disjoint」
  と誤仮定していたためfailure、正しくはsolverはcomplete residual選択のみ除外し
  extraがendpoint linesを再利用可能。修正後全件cleanroom validation合格。
  Exact CP-SAT statuses（DRAT未export）、c48以下未検査、Y0 E0/new2cover orbit
  非存在・full known orbit網羅は対象外。Tracked
  `w37-orbit-exit-low-round35-20261227`compact summary/candidates/spwalk/logs/
  scripts/REPORT/summary/independent_verification/TSV（大容量per-core raw JSONは
  scratch集計後削除）。K3561新規。
---

## 要約

Known-orbit recombination第三完了をoverlap51,50,49へ延長しました。BOTH少なくとも
片側nonliteralの全coresをCP-SAT exact列挙：c51 29,175=INF29,159+OPT16、
c50 45,996=INF45,939+OPT57、c49 74,432=INF74,413+OPT19。各OPTIMAL coreは
ちょうど1追加completion。追加c51 16(5literal+11outside)、c50 57(3literal+54outside)、
c49 occurrences19=unique18(2literal+16outside)→**新たにunique outside-sampled
known-orbit transports81 covers**。全てprofile H_A・非B-fixed。Tracked spwalkが
c51 11/11・c50 54/54・c49 16/16、合計**81/81 known1428へpositive hit**
（steps331〜658,868）→全て既知Sp orbit transports、new orbit/asymmetric0。
c52の30件と合わせsampled外explicit known-orbit transports111件になります。
New2cover orbit発見なし、固定Y0 E0は未解決です。
