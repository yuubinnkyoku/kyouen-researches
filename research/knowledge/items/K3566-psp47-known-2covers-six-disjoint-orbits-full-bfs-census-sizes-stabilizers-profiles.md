---
id: K3566
title: "PSp(4,7)は収集済みknown 2-covers上一様でない：K3554の五transvectionsによる完全BFS閉包で **互いに素な6個のPSp軌道**が存在し、tracked targets全49,191行をちょうど被覆。O1(Y0)・O2(lit1)・O3(lit7)・O5(HB lit34)は各 **8,643,600**（PSp stabilizer order16）、O4(K3550 A1)・O6(lit12)は各 **34,574,400**（stabilizer order4）。合計103,723,200 distinct known covers。Literal known10080は6軌道に1512/1512/1512/2016/1512/2016分割（profile Y0_type O1+O2=3024、H_B O3+O5=3024、H_A O4+O6=4032）。Orbit39000 distinctは5781/5906/5820/7810/5833/7846、K3550 0/0/0/2/0/1、K3558 4/6/0/10/0/10、K3561 0/0/0/39/0/42、Y0はO1のみ。Spwalk positive known1428 hitは共通1軌道でなくhit seedが属するこれら6軌道の何れかへの所属証明。**六軌道全103,723,200 coversをactual Y0と直接走査：overlap minima O1:2,O2:4,O3:2,O4:4,O5:2,O6:3、全てzero0 → 既知六軌道にY0-disjoint E0なし**。O2はK3290 outer_GSp/16 histと完全一致しY0のouter PSp partnerと確認"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- known covers six disjoint PSp orbits BFS census
- PSp not transitive on known 2-covers two orbit sizes 8643600 and 34574400
- known 2cover orbit partition six
relations:
- type: related
  target: K3554
  note: "Same five symplectic transvections generate full PSp line action order138,297,600; direct BFS closure under those generators. Orbit-stabilizer sizes /16=8,643,600 and /4=34,574,400"
- type: related
  target: K3290
  note: "Y0 PSp orbit O1 size8,643,600 consistent prior PGSp orbit17,287,200 two PSp orbits. Direct actualY0 scan O2 min4,max68 hist exactly tracked K3290 outer_GSp/16 => O2 is outer PSp partner ofY0. Prior minY0 overlap2 applies to this PGSp pair O1+O2. O3-O6 are additional orbits outside PGSp orbitY0. All six completed/scanned here"
- type: extends
  target: K3550
  note: "K3550 A1,A2 lie in large O4 size34,574,400 stabilizer4; A3 in large O6 same size. They are outside small literal orbits O1/O2/O3/O5 but still known PSp orbits containing literal seeds. Not new orbit/asymmetric and not all same orbit"
- type: related
  target: K3558
  note: "30 outside-sampled transports split O1:4,O2:6 (all10 Y0_type),O4:10,O6:10 (all20 H_A); exactly matches profile split. Positive spwalk membership now explains as one of six disjoint PSp orbits"
- type: related
  target: K3561
  note: "81 H_A outside transports split O4:39,O6:42. Prior known1428 positive hits do not mean one orbit; they mean membership in orbit of hit seed among these six. New orbit/asymmetric0 remains relative to this much larger known union"
- type: related
  target: K3567
  note: "Boolean lift bounded phase-hint models literal known1428 andY0 both known; Y0 isO1 seed; no new orbit model found"
- type: related
  target: K3569
  note: "Round37 explicit outer M4 swaps O1↔O2,O3↔O5,O4↔O6; known six-orbit union is PGSp-invariant and equals three PGSp orbits sizes17,287,200,17,287,200,69,148,800. No new PSp orbit from outer twist; outside six still open"
- type: related
  target: K3571
  note: "Round37 induced C4/C5 cycle census: every2cover contains unique-orbit C4 or C5. Per-cover counts invariant by orbit O1/O2=(412,1488),O3/O5=(292,1712),O4/O6=(342,1704); fixed-anchor conditional known completions C4=37,296,C5=6,260. Anchored exhaustive classification open"
artifacts:
- path: research/experiments/w37-full-known-orbit-round36-20261227/root_census_summary.json
  role: certificate
  note: "Root aggregated six completed orbits: seeds, sizes, stab orders16/16/16/4/16/4, raw SHA256, per-group membership counts, pairwise target intersections allzero, union49191 all rows, sum sizes103,723,200"
- path: research/experiments/w37-full-known-orbit-round36-20261227/results.json
  role: certificate
  note: "Worker final machine census: six parsed BFS complete counts/hashes/per-generator transitions; target rows49191 unique49184; pairwise intersections15 allzero; rows_found_in_K_orbits{1:49191}; union size103,723,200 formula4*8643600+2*34574400; literal profiles H_A4032,H_B3024,Y0_type3024; actual_Y0 scans all103,723,200 minima2/4/2/4/2/3 zero0; partial controls/limits"
- path: research/experiments/w37-full-known-orbit-round36-20261227/README.md
  role: source
  note: "Final worker headline/six orbits sizes/profiles/all six actual-Y0 minima2,4,2,4,2,3 noE0; files/reproduction"
- path: research/experiments/w37-full-known-orbit-round36-20261227/REPORT.md
  role: source
  note: "Detailed methods/resources/raw SHA/logs/membership/K3290 outer cross-check/correction single-known-orbit assumption/limits"
- path: research/experiments/w37-full-known-orbit-round36-20261227/orbit_raw_sha256.txt
  role: certificate
  note: "SHA256 of six raw orbit mask streams; deterministic O4 rerun same hash"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/union_membership_49191.tsv
  role: data
  note: "All49191 target rows with unique containing orbit and group/profile metadata"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O6_independent_numpy_scan.json
  role: certificate
  note: "Worker independent NumPy raw scan O6 membership flags/counts/hash validation before deletion"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/union_flags.json
  role: data
  note: "Per-target-row membership bitsets from six completed orbits; union all49191"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/inputs_manifest.json
  role: data
  note: "Targets49191 rows56B masks grouping offsets known10080, orbit39000distinct,K3550three,K3558thirty,K3561eightyone,Y0; five generator rows, hashes/input validation"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/targets_56.bin
  role: data
  note: "49191 target masks56bytes each, root/tracked verified row49076-78 equal K3550 tracked hex and Y0 row49190"
- path: research/experiments/w37-full-known-orbit-round36-20261227/src/bfs_orbit.cpp
  role: solver
  note: "Compact C++ BFS 7uint64 masks, hash set, complete closure under five generator perms; big35 variant up to35M pool. Verifies popcount/hash and prints per-orbit count/rawSHA externally"
- path: research/experiments/w37-full-known-orbit-round36-20261227/src/prep_inputs.py
  role: verifier
  note: "Clean-room transvection tables/generator perms/target masks validation"
- path: research/experiments/w37-full-known-orbit-round36-20261227/src/summarize.py
  role: verifier
  note: "Aggregates membership flags/union/pairwise intersections/orbit summary"
- path: research/experiments/w37-full-known-orbit-round36-20261227/root_O6_Y0_overlap_scan.json
  role: certificate
  note: "Root NumPy direct scan of all34,574,400 O6 masks against trackedY0: overlap min3,zero_count0, hist3:16..66:16 sum34574400, elapsed22.64s. No Y0-disjoint cover in O6"
- path: research/experiments/w37-full-known-orbit-round36-20261227/root_actual_Y0_minima.json
  role: certificate
  note: "Root rollup actual tracked Y0 overlap minima all six orbits O1:2,O2:4,O3:2,O4:4,O5:2,O6:3, zero counts all0"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O2_actual_y0_overlap_scan.json
  role: certificate
  note: "Worker regenerated O2 raw size8,643,600 scan actualY0: min4,max68,zero0,le1=0,hist exact tracked K3290 outer_GSp/16 => O2 outer PSp partner ofY0"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O3_actual_y0_overlap_scan.json
  role: certificate
  note: "O3 raw rerun scan actualY0 min2,max57,zero0,ov2=2,hist sum8,643,600"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O4_actual_y0_overlap_scan.json
  role: certificate
  note: "O4 regenerated raw34,574,400 scan actualY0 min4,max72,zero0,le1/2/3=0,ov4=56,hist sum34,574,400, all popcount100"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O5_actual_y0_overlap_scan.json
  role: certificate
  note: "O5 raw rerun scan actualY0 min2,max58,zero0,ov2=2,hist sum8,643,600"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O6_actual_y0_overlap_scan.json
  role: certificate
  note: "O6 worker copy of root actualY0 full scan min3,max66,zero0,all popcount100,hist sum34,574,400"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O1_targets_membership.tsv
  role: certificate
  note: "O1 Y0 seed size8643600 complete, rawSHA5c9233bd…aa7d4719, found7298 targets: literal1512 orbit5781 K3550 0 K3558 4 K3561 0 Y01"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O2_targets_membership.tsv
  role: certificate
  note: "O2 literal row1 seed size8643600 complete rawSHA2bf067ed…4ec406d, found7424: literal1512 orbit5906 K3550 0 K3558 6 K3561 0 Y00"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O3_targets_membership.tsv
  role: certificate
  note: "O3 literal row7 seed size8643600 complete rawSHA6a8f97b6…1b19899, found7332: literal1512 orbit5820 K3550 0 K3558 0 K3561 0 Y00"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O4_targets_membership.tsv
  role: certificate
  note: "O4 K3550 A1 row49076 seed size34574400 complete rawSHA5b4a6cc0…54743598, found9877: literal2016 orbit7810 K3550 2 K3558 10 K3561 39 Y00"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O5_targets_membership.tsv
  role: certificate
  note: "O5 literal row34 H_B seed size8643600 complete rawSHAbd7281ac…865dc3d2, found7345: literal1512 orbit5833 K3550 0 K3558 0 K3561 0 Y00"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O6_targets_membership.tsv
  role: certificate
  note: "O6 literal row12 H_A seed size34574400 complete rawSHAa0772cf8…c6204000, found9915: literal2016 orbit7846 K3550 1 K3558 10 K3561 42 Y00"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O1_bfs_run_t4.log
  role: log
  note: "O1 BFS layers20, complete1 aborted0,count8643600,wall39.762s4threads,POOL_CHECKS bad0, raw write/hash"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O4_bfs_run_p4_big35_t4.log
  role: log
  note: "O4 big35 BFS layers21 complete1 aborted0 count34574400 wall166.699s,poolchecks bad0, raw1936166400B then independent Python scan+SHA+deleted"
- path: research/experiments/w37-full-known-orbit-round36-20261227/out/O6_bfs_run_p8_big35_t4.log
  role: log
  note: "O6 big35 BFS layers22 complete1 aborted0 count34574400 wall157.49s,poolchecks bad0, raw1936166400B then SHA+deleted"
scope: "Direct exhaustive PSp(4,7) orbit closure under five transvections for six explicit seeds from tracked tested covers. Six pairwise-disjoint orbits fully enumerated, sizes exact by BFS queue exhaustion and group orbit-stabilizer. They cover all tracked targets exactly. All six were directly scanned against actual tracked Y0: overlap minima O1:2,O2:4,O3:2,O4:4,O5:2,O6:3, zero-count0 each; no Y0-disjoint E0 in this known six-orbit union. Does not enumerate all 2-cover PSp orbits: other orbits outside these six not excluded; asymmetric/trivial-stabilizer cover existence remains open. O4/O6 known covers have smaller stabilizer order4 than small orbits16, but still nontrivial; not new relative to tested seeds because seeded by/containing known covers. Raw orbit binaries regenerated for Y0 scans then deleted after deterministic SHA/membership/scan; compact logs/flags/hashes/scans tracked."
evidence: |
  **(1) Direct full PSp orbit closure under five transvections**
  K3554五symplectic transvections（v=e1,e2,e3,e4,(1,1,0,0)）line permを
  generatorsとし、400-line100-subset=| covers|を7×uint64 bitsetで保持。
  C++ hash-set BFS、frontier全部展開・queue emptyまで。Expected orbit-stabilizer
  divides|PSp|=138,297,600。Pool check bad_pop0,bad_hi0,bad_hash0。
  Small orbit 8,643,600=138,297,600/16、large34,574,400=138,297,600/4。
  一方のorbitを別seedで再走査すると同名orbitになるinside-seed controlも確認
  （literal row0はO1内pool1565712、O1再BFS同一membership7298）。
  
  **(2) Six completed disjoint orbits and exact target partition**
  ```
    orbit seed/identity     size       stab  lit   orbDist K3550 K3558 K3561 Y0  found
    O1 Y0                  8,643,600   16   1512   5781    0     4     0    1   7298
    O2 literal row1        8,643,600   16   1512   5906    0     6     0    0   7424
    O3 literal row7        8,643,600   16   1512   5820    0     0     0    0   7332
    O4 K3550 A1 row49076  34,574,400    4   2016   7810    2    10    39    0   9877
    O5 literal row34 H_B   8,643,600   16   1512   5833    0     0     0    0   7345
    O6 literal row12 H_A  34,574,400    4   2016   7846    1    10    42    0   9915
    合計                 103,723,200         10080  38996    3    30    81    1  49191
  ```
  All six BFS `complete=1,aborted=0`, counts exact. 各orbit target-found数
  上記。Pairwise target flag intersections全0。Trailing targets総数49191
  （groupsは重複maskを含むが各rowを正確に一度だけ被覆、union missing0）。
  特にliteral_known10080全10080・orbit39000 distinct全38996・K3550三件
  （A1,A2∈O4,A3∈O6）・K3558三十件（O1:4,O2:6,O4:10,O6:10）・K3561
  八十一件（O4:39,O6:42）・Y0（O1）が全てunion内。Orbit39000 occurrences
  でなくdistinct masksの分割。O5 seed row34=H_B literal。
  
  **(3) Raw SHA256・independent masks validation**
  ```
    O1 5c9233bd266daa16ad274270235cc7f4d09070ccf8c4d1cea0f7c1b4aa7d4719
    O2 2bf067ed713f330b006fb18a5ea4377dd4b9372d92bb4d1aa287108874ec406d
    O3 6a8f97b6e3acdd90ee61bea31c2b8acb53e88eec170ee751dce2963491b19899
    O4 5b4a6cc0cb5255b168d57a84689b0385f1157df7bc8fe5987d2b29ed54743598
    O5 bd7281acebce18f9b19bd0c577ff4dce594b0e1cb10c378c1d259504865dc3d2
    O6 a0772cf8dd2f275560eda6771f4b463e33a73ea6541d68dd269f0c4fc6204000
  ```
  Raw `orbit_masks_56.bin` each7uint64/mask little-endian: small484,041,600B、
  large1,936,166,400B。Worker Python独立raw-byte scanがmembership flags再現。
  RootもO1 rawをNumPy memmapでsample701 masks全weight100、index0/1/5/100/
  1565712全loads{2:400}、Y0-overlap histogram sum8,643,600、Y0 manifest一致
  （seed row mappingでrow0=actual first literal等）確認。Large rawはSHA・
  Python scan後disk節約のため削除、trackedにはcompact TSV/log/SHAのみ。
  
  **(4) Orbit profile classes・stabilizers**
  PSp geometry automorphismはskew-CN profile保存。Worker報告：
  - O1+O2は全covers profile **Y0_type**、literal各1512で合計3024＝
    literal known10080全体のY0_type class全件。
  - O3+O5は全covers profile **H_B**、literal各1512合計3024＝H_B class全件。
  - O4+O6は全covers profile **H_A**、literal各2016合計4032＝残りH_A class全件。
  故にknown10080のskew-profile分割はY0_type3024＋H_B3024＋H_A4032=10080。
  K3558 outside30のprofile（Y0_type10=O1/O2, H_A20=O4/O6）と完全一致。
  Small orbits stabilizer order16（D16 conjugates; O1 Y0 K3518と整合）。
  Large O4/O6 stabilizer order4（orbit-stabilizer exact）。Round37 K3569でexplicit stabilizer wordsにより **Stab_PSp≅V4=C2×C2** と確定。Large orbitsはasymmetric/trivial stabilizerでなく非自明V4対称性を持つ。Small order16四軌道の抽象型は未確定。
  O4/O6 size same suggests outer pair like O1/O2,O3/O5 but outer-twist mapping
  not directly tested here; 主張しない。
  
  **(5) Fixed-Y0 E0への帰結：O6直接走査・O4再走査**
  Root saved O6 raw(34,574,400 masks)をtracked Y0とbitwise popcount direct
  scan（NumPy22.64秒）。Overlap-with-Y0 histogram：
  `{3:16,4:48,5:304,6:584,7:2192,8:6768,9:15144,10:33208,11:66376,
  12:127264,13:208672,14:331888,15:502392,16:705648,17:966584,18:1242824,
  19:1535176,20:1808828,21:2067504,22:2260912,23:2379664,24:2441720,
  25:2421272,26:2328712,27:2169432,28:1983064,29:1750648,30:1512312,
  31:1278632,32:1046624,33:853528,34:663720,35:516856,36:384952,
  37:285912,38:209840,39:148016,40:104824,41:73096,42:49080,43:32320,
  44:21836,45:13184,46:8360,47:5424,48:3568,49:2264,50:1264,51:736,
  52:368,53:344,54:208,55:128,56:72,57:56,60:16,66:16}` sum34,574,400,
  **min3, zero0**。O6にY0-disjoint coverなし。
  O4はraw deletion後だったため同一big35 exeで再生成し全34,574,400をactualY0
  と同様direct走査（145.695秒BFS、run raw SHAは初回と同一5b4a6cc0…）。
  **O4 min overlap4、count_zero0、count_le1/2/3=0、max72、hist sum34,574,400**。
  更にO2(literal1),O3(literal7),O5(HB literal34)もraw再生成しactual Y0を
  full direct scan（各8,643,600、all popcount100）：
  ```
    orbit size       min overlap Y0  max  zero/le1  notes
    O1    8,643,600   2              100  0/0       start=Y0; K3290 PSp min2
    O2    8,643,600   4               68  0/0       hist exactly tracked K3290 outer_GSp/16; outer PSp partner ofY0
    O3    8,643,600   2               57  0/0       ov2=2
    O4   34,574,400   4               72  0/0       ov4=56
    O5    8,643,600   2               58  0/0       ov2=2
    O6   34,574,400   3               66  0/0       ov3=16
  ```
  六軌道全**103,723,200 covers**がactual Y0とoverlap≥2、zero0。
  これらは既知六軌道内にY0-disjoint E0が存在しない直接全数証拠。
  O2 histとK3290 tracked outer_GSp/16（min4,ov4=56,ov5=128,...ov68=1）
  完全一致→O2がY0のouter PSp partnerであることも直接確認。O2/O4、O3/O5等
  のouter pair推測は各hist一致あるのみ全pair未証明。全2cover universeでの
  E0非存在やnew orbit非存在は依然主張しない。
  
  **(6) 意味・限界・以前の表現の補正**
  Tracked round27–35で「known orbit transports」と呼んだ集合は、実際には
  単一PSp軌道でなく **六つの互いに素なPSp軌道のunion**。各spwalk positive
  known1428 hitはwalkが到達したseed（known1428 member）と同じPSp軌道に
  属する証明であり、そのseedがいずれのorbitかで6分類される。Positive hitの
  既知性・非新規性の結論は正しいが、singular known orbitという含意は誤り。
  K3550 A1–A3がknown1428へhitした事実は、O4/O6が小orbit外でも既知literal
  seedsを含むため矛盾しない。K3550三件はnew orbit/asymmetricでなく、
  stabilizer order4の大きなknown PSp orbitsに属する。
  六軌道合計103,723,200 coversは|PSp|138,297,600の75%に相当する膨大な
  既知union baseline。New orbit探索の正しいbaselineはこの六軌道。
  しかしPSpの全2cover orbitを分類したわけでなく、六軌道外のorbit・
  固定Y0 E0・asymmetric cover非存在は未解決。BFS/Direct scan computational、
  Lean/DRAT形式化なし。Tracked `w37-full-known-orbit-round36-20261227`。
---

## 要約

K3554の五transvectionsによる完全BFS閉包を六つのseedから実行し、PSp(4,7)が
収集済みknown covers上一様でないことを確定しました。互いに素な完全PSp軌道は
**O1(Y0)・O2(literal1)・O3(literal7)・O5(H_B literal34)が各8,643,600**
（stabilizer order16）、**O4(K3550 A1)・O6(H_A literal12)が各34,574,400**
（stabilizer order4）。合計**103,723,200 distinct known covers**。六軌道は
tracked targets全49,191行を過不足なく被覆し、literal known10080は
1512/1512/1512/2016/1512/2016に分割（Y0_type3024=O1/O2、H_B3024=O3/O5、
H_A4032=O4/O6）。Orbit39000 distinctは5781/5906/5820/7810/5833/7846、
K3550はO4:2・O6:1、K3558は4/6/0/10/0/10、K3561は39/42（O4/O6）。
以前の「known Sp orbit transports」は単一共有軌道でなく、これら六軌道の
unionへの所属を指す補正が必要。Positive spwalk known membership自体は正しい。
六軌道全103,723,200 coversをactual Y0と直接走査しoverlap minimaは
O1:2,O2:4,O3:2,O4:4,O5:2,O6:3、全てzero0→既知六軌道にY0-disjoint E0なし。
O2はK3290 outer_GSp/16 histと完全一致しY0のouter PSp partnerと確認。
Stabilizer order4の大きな既知軌道を含む一方、六軌道外の新orbit/asymmetric
coverや固定Y0 E0非存在は未解決です。既知baselineは単一軌道でなく六軌道。
