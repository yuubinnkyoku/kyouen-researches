---
id: K2342
title: "命題（3 quasi rayの構造均一性と残り2家族の実験的完全決定）: K2331分解の3 quasi ray（groups[1] canon [[0,1],[1,2]] m[1,110] holes[2] inc法則16m・groups[27] 6-ray文法T(2,1) m[10,110] holes[11] inc法則16m-56〔K2341で全称証明済み〕・groups[55] 6-ray文法+(2,2),(2,3)尾部 m[13,110] holes[14] inc法則20m-100）はすべて「prefix@m0-2（E1b型4ブロックregime-exit状態・published anomalous_prefixレコードと状態・incがbyte-equal・家族内でちょうど1メンバーのみcensus可視）+ hole@m0-1（E1型3ブロックedge状態・4ブロック宇宙の外・総incはray法則と厳密一致＝inc-on-law恒等式）+ ray@m0（ブロック長妥当性恒等式による構造的閾値・n_ray==110-m0+1）」の均一構造を持ち、quasi/cleanの二分は正確にprefix可視性（狭義減少の可視性関数・非負根は唯一）であること。残り2本の家族が実験的に完全決定されたこと: (1) quasi #1はseedなし家族 T''(e)=(0,1),(1,2)^e のe=1メンバーで、閉形式 G''(e,m)=((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1))・inc=(e+1)(8m+2-2e)〔e=1: 16m・published法則と一致〕・m0=e+2（block1長恒等式m-e-2）がe∈[1,6]・m∈[m0..m0+20]∪{200,500,1000}で厳密一致（per-step inc [8m+2, 8m-4t+2 (t=1..e)]はt依存——K2339の(2,2)^fループに続く系列2例目のループ変数依存inc）。(1,2)^eループはMERGE-EVERY-STEPループ（各pushのsingleton (t-1,t-1) がblock0 (-1,-1) にmergeし(-1,e-1)まで成長する）で、K2334〜K2341の条件付きno-mergeループの構造的对極——系列最小の全称証明候補。census足跡はe=1のみ（immortal・cap差4m・e>=2は空window）、prefix可視マージンは2（18<=20）。hole@2は3ブロック ((-1,0),(3,6),(8,9))・総inc 32=16*2がray法則上（inc-on-law）。prefix@1は4ブロック ((-1,-1),(1,1),(3,3),(6,6))・inc 18（ray法則16+dev 2e）でpublished anomalous_prefixとbyte-equal。(2) quasi #3はpublished 4-rayテンプレート [[0,0],[0,1],[1,1],[1,2],[1,1],[1,2],[2,2],[2,3]]（可変count (b,e,f)・K2331 step 2の45族分解の1つ・census clean rayメンバー (4,1,1),(3,2,2),(3,1,1),(2,2,1) の4本）の(2,1,1)メンバーで、e=f=1スライスの閉形式 G'(b,m)=((-1-b,-b),(0,1),(4,m-7-2b),(m-5-2b,4m))・inc=(4b+12)m-2(b+3)(b+8)（完全分解切片——K2340/K2341に続く完全分解型）・m0=2b+11（block2長恒等式m-2b-11）がb∈[2,8]・m∈[m0..m0+20]∪{200,500,1000}で厳密一致。census足跡: b=2 quasi（immortal・cap差は定数100で傾きちょうど0）+ b=3 clean ray [17,33]（=published groups[124]・inc [24,-132]・schema byte-equal）+ b=4 clean ray [19,21]（=published groups[200]・inc [28,-168]・schema byte-equal）+ b∈[5,8]は空window（canonのcensus不在が予言どおり確認）。hole@14は3ブロック ((-3,-2),(0,1),(5,56))・総inc 180=20*14-100がray法則上。prefix@13は4ブロック ((-3,-2),(0,1),(5,51),(53,53))・inc 258（ray法則160+dev 16b+66）でpublished anomalous_prefixとbyte-equal・可視マージン2（258<=260）。prefix可視性関数 f(b)=-6b^2-14b+54 はbについて厳密減少（増分-(12b+20)<0）でf(2)=2>=0・f(3)=-42<0 → 可視はb=2のみ（K2341 D3b(vii)と同一パターン・fは全b∈[2,8]で直接capマージンと厳密一致）。新辺型: m0-3で(2,2)尾部pushがスキップ（x==y==3・block2角落点(3,3)）——prefixの一つ下のスキップ点はF1/F2のquasiメンバーには不在（F2のm0-3は完走・F1のm0-3はW定義域の下）。検証はpublished q20_extract.sym_applyによる厳密replay（QUASIUNIFORM_OK checks=79・2回実行byte-identical・<1秒）で、3 quasi groupのpublishedレコード（canon・inc法則・schema・n・mlo・mhi・holes・n_ray・anomalous_prefix）がすべて閉形式・replayとbyte-equal、mlo==m0-2・holes==[m0-1]・n_ray==110-m0+1・hole inc-on-lawが3/3で成立。"
kind: proposition
status: computed
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, quasi-ray-structure, census-visibility, family-template, closed-form-derivation, census-edge-law, anomalous-prefix-theorem, fully-factored-cap-algebra, merge-every-step-loop, prefix-visibility-function]
aliases: [quasi-uniform-3rays, quasi-ray-uniformity, l3-quasi-uniform-1605z]
relations:
  - type: extends
    target: K2341
    note: "K2341が6-rayテンプレートのquasiメンバー(2,1)に対して全称証明した構造（prefix@m0-2はE1b regime-exit状態X・hole@m0-1はE1 edgeでinc-on-law・ray@m0は構造的閾値・prefix可視はD3b(vii)により(2,1)唯一）が、残り2本のquasi rayでも実験的に完全に再現された。prefix可視性の一意性パターン（狭義減少関数・非負根唯一）は3家族共通。K2341のE1c/E1c2恒等式に対応するinc-on-law/dev恒等式がF1（dev 2e）・F3（dev 16b+66）でも厳密成立。"
  - type: extends
    target: K2331
    note: "K2331の3 quasi ray（異常prefix 3メンバー）の構造が均一であることが確定し、うち2家族の閉形式が実験的に完全決定された。quasi #3はstep 2の45族テンプレートの1つ（4-rayテンプレート (b,e,f)）の(2,1,1)メンバーであることが特定され、このテンプレートの全称証明（4 clean ray+1 quasiメンバー）が自然な次目標。quasi #1の家族T''(e)は45族の外（clean ray 0本のquasi-only家族）。"
  - type: depends_on
    target: K2318
    note: "replay機械はpublished q20_extract.sym_apply（pin済みblob・相対import）。閉形式の導出・検証はすべてこの公開replayによる。"
  - type: depends_on
    target: K2310
    note: "census意味論（可視性⟺inc<=cap 20m・4ブロック宇宙）の上に可視性・hole・quasi/clean二分の主張を置く。"
  - type: related
    target: K2339
    note: "F1の(1,2)^eループのper-step inc 8m-4t+2はt依存で、K2339の(2,2)^fループ（2m-8b-4t-20）に続く系列2例目のループ変数依存per-step inc。"
  - type: related
    target: K2334
    note: "F3切片のcap差 20m-inc=(8-4b)m+2(b+3)(b+8) は完全分解型（K2340/K2341に続く）。b=2では傾きがちょうど0でcap差は定数100——系列初の定数cap差メンバー。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214/scripts/quasi_uniform.py
    role: verifier
    note: "検証スクリプト（QUASIUNIFORM_OK checks=79・2回実行byte-identical・<1秒）。A1-A6 F1家族（閉形式state/inc/per-step・m0法則・hole 3ブロックinc-on-law・prefix dev 2e・census足跡・published groups[1]とのbyte-equal tie-in）・B1-B7 F3切片（閉形式・m0法則・hole・prefix dev 16b+66・m0-3スキップ点・census足跡とf(b)代数・published groups[55]/[124]/[200]とのbyte-equal tie-inとT'(b>=5)不在確認）・C1-C2 F2再検証と3 quasi group均一性（mlo==m0-2・holes==[m0-1]・n_ray==110-m0+1・prefix byte-equal・hole inc-on-law・m0構造的）。依存はpin済みpublished blob（0930z q20_extract、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214/output/quasi_uniform_output.json
    role: output
    note: "機械ログ（3家族サマリ・F3のprefix可視性関数・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214/output/quasi_uniform_stdout.txt
    role: output
    note: "stdoutログ（notes 16件・checks 79・QUASIUNIFORM_OK終端行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214/README.md
    role: document
    note: "均一性テーゼ・3家族の閉形式表・quasi/clean二分=prefix可視性の説明・検査内訳・再生手順・エピステミック開示。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-uniform-1605z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 2本（0930z q20_extract、1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。K2331が4ブロックleftoverの255正準グループを226 clean ray+3 quasi ray+26 singletonに分解した際、3 quasi rayは「異常prefix 3メンバー」として構造未解明のまま残されていた。K2341が第1本（6-rayテンプレートの(2,1)メンバー）を全称証明し、本項は残り2本の家族をpublished replayによる厳密実験で完全決定し、3本すべてが同一の3部分構造（prefix@m0-2/hole@m0-1/ray@m0）を持つことを機械検証した。エピステミック格付けはcomputed（F2のみK2341により全称証明済み）。

## 新構造

- **均一性テーゼの確定（系列初のcross-family構造定理・computed）**: 3 quasi rayはいずれも「m0-2に4ブロックregime-exit prefix（可視は家族内ちょうど1メンバー）・m0-1に3ブロックhole（総incはray法則上=inc-on-law）・m0からray（構造的閾値）」。quasi rayは異常ではなく、ordinary文法家族の唯一prefix可視なメンバーであることが3家族で確認された。
- **prefix可視性関数の普遍パターン**: F1（可視e=1・マージン2）・F2（K2341 D3b(vii)・f(2,1)=20）・F3（f(b)=-6b^2-14b+54・f(2)=2・f(3)=-42）すべて狭義減少で非負根は唯一。F3のfは全b∈[2,8]で直接capマージンと厳密一致。
- **F1のMERGE-EVERY-STEPループ**: (1,2)^eループの各pushのsingleton (t-1,t-1) がblock0にmergeして成長する。K2334〜K2341の条件付きno-mergeループの対極で、系列最小（2ループ・seedなし）の全称証明候補。
- **F3の定数cap差メンバー**: b=2では傾きがちょうど0でcap差は定数100。系列初。
- **F3の新辺型（m0-3スキップ点）**: (2,2)尾部pushがx==y==3でスキップ。prefixの一つ下にスキップ点を持つのはF3のみ。
- **quasi #3の45族テンプレート帰属**: groups[55]は4-rayテンプレート (b,e,f)（メンバー (4,1,1),(3,2,2),(3,1,1),(2,2,1)）の(2,1,1)メンバー。quasiメンバーを持つテンプレートの全称証明（4 clean ray+1 quasi）が次目標。

## 先行結果との関係

- K2341のE1b/E1/E2構造とD3b(vii)が、異なる2家族で実験的に再現された（inc-on-law恒等式・dev恒等式・可視性一意性）。
- K2331の3 quasi rayの構造問題がcomputedで完結（F2はproved）。残る昇格作業はF1/F3の全称化のみ。
- K2339のt依存per-step incがF1でも出現（2例目）。
- published groups[1]/[27]/[55]/[124]/[200]の全レコードが閉形式・replayとbyte-equal。F3切片のcensus足跡予言（b=3は[17,33]・b=4は[19,21]・b>=5不在）が完全的中。

## 対象範囲

F1: e∈[1,6]のreplay検証（m∈[m0..m0+20]∪{200,500,1000}）とe>=7のcensus代数（空window）。F3: e=f=1スライスのb∈[2,8]（同上）とb>=9の代数。F3の一般(b,e,f)（(2,2,1)・(3,2,2)メンバーを含む全テンプレート）は本項の範囲外。F2はK2341の全称証明の再検証のみ。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。

## 現在の根拠

機械検証（kit README参照）:

1. F1閉形式: G''(e,m)・inc=(e+1)(8m+2-2e)・per-step [8m+2, 8m-4t+2]がe∈[1,6]・m∈[m0..m0+20]∪{200,500,1000}で0不一致。m0=e+2は最小一致m探索で検証（block1長恒等式m-e-2による構造説明）。hole@m0-1は3ブロック ((-1,e-1),(e+2,3m),(4m+1-e,4m+1)) で総inc==ray法則。prefix@m0-2の総inc==ray法則+2e。
2. F3切片閉形式: G'(b,m)・inc=(4b+12)m-2(b+3)(b+8)・m0=2b+11がb∈[2,8]で0不一致。holeは3ブロック ((-1-b,-b),(0,1),(5,4m))・inc-on-law。prefixは4ブロック ((-1-b,-b),(0,1),(5,4m-1),(4m+1,4m+1))・dev 16b+66。m0-3はスキップ点。
3. census足跡（厳密整数代数）: F1はe=1のみimmortal（cap差4m）・e>=2空window。F3はb=2 immortal（cap差定数100）・b=3 window [17,33]・b=4 window [19,21]・b>=5空window。prefix可視性: F1は18<=20（e>=2はprefix inc>cap）、F3はf(b)代数（狭義減少・f(2)=2・f(3)=-42・直接マージン一致検証）。
4. published tie-in: groups[1]（canon・inc [16,0]・schema・n=109・mlo=1・mhi=110・holes=[2]・n_ray=108・anomalous_prefix [[1,状態,18]]）・groups[27]（K2341 E1b/E1構造とのbyte-equal再検証）・groups[55]（inc [20,-100]・n=97・holes=[14]・n_ray=96・anomalous_prefix byte-equal・schema==閉形式）・groups[124]（inc [24,-132]・m[17,33]・n=17・schema byte-equal）・groups[200]（inc [28,-168]・m[19,21]・n=3・schema byte-equal）・T'(b∈[5,8]) canonのcensus不在。
5. 均一性: 3/3で mlo==m0-2・holes==[m0-1]・n_ray==110-m0+1・prefix byte-equal・hole 3ブロック inc-on-law・m0構造的。

## 限界

- computed格付け: F1/F3の閉形式は有限replay（m<=1000・各6-7メンバー）と厳密整数代数による検証であり、全(e,b,m)についての全称証明ではない。単一段階補題機械（K2318/K2341パターン）による全称化が次課題（F1が最小候補）。
- F3の一般(b,e,f)テンプレート（4 clean rayメンバー (2,2,1),(3,2,2)を含む）は未解析。quasi #3のprefix可視性の一意性はe=f=1スライス内でのみ確定。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
