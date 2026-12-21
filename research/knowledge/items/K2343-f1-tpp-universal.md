---
id: K2343
title: "定理（seedなし族 T''(e)=(0,1),(1,2)^e の全称記号証明・K2331分解3 quasi ray中第2本 groups[1] の完全定理化）: 任意の e>=1, m>=m0(e)=e+2 で文法 T''(e) が W(m) 上で完走（skipなし）し G''(e,m)=((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1)) に厳密到達すること。総incは (e+1)(8m+2-2e)（ステップinc: seed 8m+2・ループ第tステップ 8m-4t+2——系列初のt依存ループinc）。cap差が完全分解形 20m-inc=2[(6-4e)m+(e-1)(e+1)]（切片 (e-1)(e+1) が線形因数に分解——K2340/K2341に続き3回連続の完全分解型）。帰結: e=1 は ray不滅（gap 4m>0・oracle証明・全m>=3）で hole m=2 可視（マージン8）・prefix m=1 可視（マージン2）、e>=2 は全領域で不可視（ray: 傾き6-4e<0 かつ gap(m0)=2(-3e^2-2e+11)<0（e:=2+R'シフトで全モノミアル負）・hole: マージン h(e)=-6e^2+4e+10（h(1)=8, h(2)=-6・増分-12e-2<0）・prefix: マージン g(e)=-6e^2+10e-2=2-(e-1)(6e-4)（g(1)=2, g(2)=-6・増分-12e+4<0 on e>=1）・sub-prefix m<=e-1: E2で絶対不可視（m>=3はE1 push時点の累積 6m^2+4m>20m（2m(3m-8)>0）で以降各ステップ+6以上・m=2(e>=3)は累積46>40・m=1(e>=2)は累積24>20）。よって族のcensus足跡はちょうど {e=1} で、族内のquasi/clean二分は正確にprefix可視性 g(e)>=0（e=1のみ）——K2342の均一性テーゼのF1側が全称証明された。HEADLINE（新構造・系列初）: (1) (1,2)ループがMERGE-EVERY-STEPループ——各pushのsingleton (t-1,t-1) がblock0 ((-1,t-2)) にTIGHT恒等式 t-1=(t-2)+1 で、singleton (4m-t+1,4m-t+1) がblock3 ((4m-t+2,4m+1)) にTIGHT恒等式 4m-t+2=(4m-t+1)+1 で、毎ステップマージ——K2334〜K2341のno-mergeループ（r_minus_s/d_minus_sリンクでwandering singletonをブロックから遠ざける）の構造的双対。両マージが恒等式で毎ステップ発火するためno-mergeドメインリンクが一切不要（L2のドメインはステップ局所 m>=t+2 のみ）——系列最小の全称証明（seed 1 push・ループ1本・補題4本+代数）。(2) quasi ray groups[1]（canon [[0,1],[1,2]]・inc法則 [16,0]・m[1,110]・holes [2]・n=109・n_ray=108・anomalous_prefix [[1,((-1,-1),(1,1),(3,3),(6,6)),18]]）が完全定理化: (a) anomalous prefix（m=1=m0-2・e=1）はseed退化ケース（block0 (0,0) がseed pushで消滅）で到達する4ブロック状態、総inc 18=ray法則+2e（E1b2恒等式 6e^2+10e+2==INC(e,e)+2e のe=1点・publishedレコードとbyte-equal）。(b) e>=2のprefixは5ブロックregime-exit状態 P(m)=((-1,m-2),(m,m),(m+2,3m),(3m+2,4m),(4m+2,4m+2))（E1b・マージなし——singleton (m,m) はblock0にちょうど1及ばず・最後のinc 6m+2）。(c) hole（m=m0-1=e+1）はE1 3-block edge（最終(1,2) pushがblock1 (m-1,m-1) を消滅）で状態 D(m)=((-1,m-2),(m+1,3m),(3m+2,4m+1))・最後のinc 4m+6・総incはray法則上（inc-ON-law恒等式 6m^2+4m|m=e+1 == INC(e,e+1)——(1): 32=16*2・published holeとbyte-equal）。(d) ray本体は[m0,110]（n_ray=108=110-m0+1）、m0=e+2はblock1長恒等式 m-e-2>=0 で構造的（W1・G''(e,m)が妥当ブロック状態⟺m>=e+2・replay状態は常に妥当（G1）なのでcensus端法則 mlo==m0-2・hole==m0-1 が構造的帰結）。(3) prefix可視性関数 g(e)=-6e^2+10e-2 はeについて厳密減少（増分-12e+4<0 on e>=1）で非負点はe=1のみ——K2341 D3b(vii) f(b,e)・K2342 F3 f(b) と同一パターン（狭義減少・非負根の唯一性でquasi/clean二分を決定）。これにより3 quasi ray中2本（F2=K2341・F1=本項）が全称定理化され、K2342均一性テーゼ（prefix@m0-2・hole@m0-1 inc-on-law・ray@m0・二分=prefix可視性）の証明済みメンバーが2/3に（F3はcomputed・次課題）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, quasi-ray-structure, fully-factored-cap-algebra, merge-every-step-loop, anomalous-prefix-theorem, census-edge-law, visibility-function]
aliases: [f1-tpp-universal, quasi-ray-second-theoremized, l3-f1-1611z]
relations:
  - type: extends
    target: K2342
    note: "K2342（computed）が導出したF1閉形式 G''(e,m)=((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1))・inc=(e+1)(8m+2-2e)・m0=e+2 とmerge-every-stepループ予想が本項で全称証明された（fit→proof昇格）。K2342の均一性テーゼ（3 quasi rayのprefix@m0-2/hole@m0-1/ray@m0構造・二分=prefix可視性）のF1側が定理化され、証明済みメンバーはF2(K2341)+F1(本項)の2/3。残るF3（4-rayテンプレート(b,e,f)の(2,1,1)メンバー・e=f=1スライスはK2342で導出済み）の全称化が次課題。"
  - type: extends
    target: K2331
    note: "K2331分解の3 quasi ray中第2本 groups[1] の完全定理化。step 2の45族テンプレートに含まれないseedなし最小族がテンプレート族と同じ機械で全称証明可能なことを示し、4ブロックleftoverのquasi rayがすべて族の構造的メンバーとして説明される見通しが強まった（残り1本）。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import・published blobは無変更）。変数スロット (m,r,d,s)=(m,e,-,t)。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。D2 norm恒等式がincの状態関数性を機械検証。"
  - type: related
    target: K2341
    note: "第1 quasi ray定理（6-rayテンプレート・3,668 checks）との対照: 本項は系列最小（補題4本・79 checks・seedなし2ループ）。K2341の(1,2)ループはr_minus_sリンクでno-mergeを守備、本項の(1,2)ループは両マージTIGHT恒等式で毎ステップmerge——ループ守備の2類型（no-merge link vs merge-every-step identity）が確定。prefix可視性関数も同型（K2341 f(b,e) 増分-12b-4e-4 / 本項 g(e) 増分-12e+4——いずれも狭義減少・非負根唯一）。"
  - type: related
    target: K2334
    note: "テンプレート族全称証明シリーズ（K2334〜K2341）の外挿として、テンプレートでないseedなし族にも同一機械がそのまま作用することを確認（機械の一般性）。cap完全分解は3回連続（K2340/K2341/本項）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214/scripts/l3_f1.py
    role: verifier
    note: "証明スクリプト（F1PROOF_OK checks=79、2回実行byte-identical、<2秒）。L1 seed補題（m>=2・inc 8m+2）・L2 MERGE-EVERY-STEPループ補題（m>=t+2・t>=1・inc 8m-4t+2・両マージTIGHT・no-mergeリンク不要——系列初）・E1 hole補題（block1消滅・inc 4m+6）・E1b prefix補題（マージなし5ブロックexit・inc 6m+2）・W1閾値補題（block1長恒等式 m-e-2>=0・off-thresholdシフト全モノミアル負）・G1 replay衛生（手証明+R1グリッド機械検証）・D1望遠鏡3本（ray/hole 6m^2+4m/prefix 6m^2+10m+2）・D2 norm恒等式・D3 cap代数（完全分解+e=1不滅oracle+e>=2空window代数）・D3b族足跡代数（g/hマージン厳密減少・inc-ON-law恒等式・prefix total==law+2e）・D4合成マージン・E2 sub-prefix絶対不可視（3全称ケース+グリッド66点0 kept）・R1 replayグリッド272点（全中間状態妥当・全inc>=6）・R1b edge点・R2足跡グリッド（e in [1,12]×m in [1,110]・e=1全m可視・e>=2不可視0例外）・R3 published b4-log tie-in（groups[1] byte-equal・T''(e>=2) canon不在予言的中）。依存はpin済みpublished blob（0930z pair_push_family/q20_extract、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214/output/f1_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ・R1/R2/R3統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214/output/f1_stdout.txt
    role: output
    note: "stdoutログ（notes 16件・checks 79・F1PROOF_OK終端行・2回実行byte-identical）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214/README.md
    role: document
    note: "主張・補題鎖・MERGE-EVERY-STEP構造の説明（no-mergeループとの双対）・系列内位置づけ（F1/F2 proved・F3 computed）・エピステミック開示・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 3本（0930z pair_push_family.py/q20_extract.py・1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverを226 clean ray+3 quasi ray+26 singletonに分解したうちの第2 quasi ray groups[1]（canon [[0,1],[1,2]]）の所属族。K2342がこの族をseedなし文法 T''(e)=(0,1),(1,2)^e（e>=1）として同定し閉形式を導出した（computed）。本項はそれを公開済み単一段階補題機械（K2318のMP環+corner oracle）で全称証明する。文法は push-chain 形式: seed (0,1)、(1,2) を e 回（各pushは現在状態のブロックindex (i,j) に作用）。族は45族テンプレートのいずれにも含まれない（seed block (0,0) を持たない最小族）が、同一機械がそのまま作用する。

## 新構造

- **MERGE-EVERY-STEPループ（系列初）**: L2の(1,2)ループは毎ステップ2つのマージをTIGHT恒等式で起こす: singleton (t-1,t-1) がblock0 ((-1,t-2)) に（t-1=(t-2)+1）、singleton (4m-t+1,4m-t+1) がblock3 ((4m-t+2,4m+1)) に（4m-t+2=(4m-t+1)+1）。K2334〜K2341の全ループはno-mergeリンク（r_minus_s/d_minus_s）でwandering singletonをブロックから遠ざけていた。本項はその双対で、マージが恒等式として毎ステップ発火するためドメインリンクが一切不要（L2はステップ局所 m>=t+2 のみ）。ループincがt依存（8m-4t+2）なのも系列初。
- **quasi ray groups[1] の完全定理化（第2本）**: prefix（e=1: seed退化でblock0消滅の4ブロック状態・inc 18=法則+2e）、hole（E1: block1消滅の3ブロック・inc-on-law）、ray（[m0,110]・m0=e+2はblock1長恒等式で構造的）、prefix一意性（g(e)厳密減少・非負点e=1のみ）のすべてが機械検証済み構造になった。published b4-logのanomalous_prefix・holeレコードとbyte-equal。
- **族足跡の全称完全決定**: e=1はprefix可視（マージン2）+hole可視（マージン8）+ray不滅（gap 4m・oracle）、e>=2は全領域絶対不可視（ray空window・hole/prefixマージン負・sub-prefix E2）。足跡はちょうど{e=1}。族内quasi/clean二分=prefix可視性のテーゼ（K2342）がF1で全称確定。

## 先行結果との関係

- K2342のF1閉形式・m0法則・census足跡（e=1のみ）がすべて観測・replayから全称証明へ昇格した。
- K2331の3 quasi rayのうち2本（groups[27]=K2341・groups[1]=本項）が完全定理化。残り1本（groups[55]・F3）はK2342でe=f=1スライス閉形式まで導出済みで、本項と同じ機械での全称化が自然な次ステップ。
- prefix可視性関数のパターン（狭義減少・非負根唯一で二分を決定）が3族すべてで同型（K2341 f(b,e)、本項 g(e)、K2342 F3 f(b)）——quasi rayの「異常な接頭辞」が族の構造定理になる見通しが強まった。

## 対象範囲

T''(e) 族のみ（e>=1, m>=1）。他の2 quasi ray（F2はK2341で証明済み・F3はK2342でcomputed）と45族テンプレートは本項の外。11×11空盤はUNKNOWN・verdicts不消費・check.py/build.py未実行（repo checkoutなし・fast-lane慣例）。

## 現在の根拠

l3_f1.py（F1PROOF_OK checks=79・2回実行byte-identical）: 単一段階補題L1/L2/E1/E1b/W1（MP環・corner oracle）、D1/D2/D3/D3bの厳密多項式・整数代数、E2の3全称ケース、合成論法（README）。G1（replay衛生）は手証明+R1グリッド全点機械検証。有限開示: R1/R1b replayグリッド、R2足跡グリッド、R3 census tie-in、E2グリッド。依存はpin済みpublished blob。

## 限界

- F3（4-rayテンプレート(b,e,f)）は未証明（K2342のe=f=1スライス導出が足場）。
- G1は手証明（sym_applyの空ブロック除去・隣接マージの帰納）で、R1グリッドでのみ機械検証。全称等価の形式化は機械の一般論として今後の課題。
- censusグルーピング意味論（canon集計・holes/nフィールドの定義）はpublished b4-logの実装に依拠し、本項はreplay意味論で足跡を証明（R2/R3でpublished記録と一致確認）。
