---
id: K2335
title: "定理（30-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(2,2)^d の全称記号証明）: 任意の b>=1, d>=1, m>=2b+2d+7 で文法 T(b,d)（(1,2)runのcountは(0,1)runと同じくb——census格子関係 c==b を族の定義とする）が W(m) 上で完走（skipなし）し F(b,d,m)=((-1-b,-b),(1,d+1),(d+3,m-2b-d-4),(m-2b-d-2,4m)) に厳密到達すること。総incは (6+4b+2d)m+(-2b^2-4bd-2d^2-10b-10d-12)（ステップinc: seed 2m・各(0,1) push 2m・第1(1,1) push 2m-2b-4・各(1,2) push 2m-4-2b（t非依存）・第2(1,1) push 2m-4b-8・(2,2) push #(t+1) 2m-12-4b-4t・全ステップinc>=4）。cap差 20m-inc=2[(7-2b-d)m+(b+d+2)(b+d+3)] から: 2b+d<=7 の9ペアは全 m>=m0 で可視（不滅。K2333の83本のimmortal rayのうち9本が証明済みに昇格し、K2334の28本と合わせ累計37/83）、2b+d>=8 は m<=(b+d+2)(b+d+3)/(2b+d-7) まで可視で death_m=floor((b+d+2)(b+d+3)/(2b+d-7))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・分子の因数分解形が特徴的）。F(b,d,m) が妥当なブロック状態であるのは m>=2b+2d+7 のときかつそのときに限り（block2長恒等式 m-2b-2d-7。K2331 step 5のcensus端法則 mlo==m0 がこのテンプレートでも構造的帰結）、m=m0-1 では文法は完走するが最終(2,2) pushがblock2を消滅させ3ブロック状態 ((-1-b,-b),(1,d+1),(d+4,4m)) に到達し、m=m0-2 では最終(2,2) pushが x==y 衝突で停滞する。新技法: (1,2)ループのwandering singletonがblock0へmergeするのは t=b-1 のときのみという、K2332/K2334には無かったループ内条件付きmergeを、Dom の r_minus_s リンク（b>=t+2）で初めて解決（非mergeループL4aとmerge push L4bに分割）。新事実（K2334との対比）: このテンプレートには1点可視windowが存在しないことの全称証明（D3b整数代数: 1点window条件 62-(s+b)<W<=55（W=3b^2+4bd+d^2-5b-12d・s=b+d）が全 b,d>=1 で空——b>=5 は corner W(5,1)-55=4>0 と両変数への正の整数増分で、d>=13 は W>=d^2-8d-2>55 で、残り b∈[1,4],d∈[1,12] は厳密検査で0）。よってテンプレートの m<=110 census足跡はちょうど30 ray（9 immortal+21 windowed・0 singleton）と完全確定（K2334の67-rayテンプレートが2 singletonを持ったのと対照的）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, conditional-merge, no-singleton-algebra]
aliases: [b4t30-template-universal, 30-ray-template-proof, l3-b4t30-1303z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が45族テンプレートの第2位として特定した (0,0),(0,1),(1,1),(1,2),(1,1),(2,2)（30 ray・可変count位置[1,3,5]・hull_dim 2・census格子関係 c==b）の全称証明。step 3の閉形式 inc=(6+4b+2d)m+(-2b^2-4bd-2d^2-10b-10d-12)（hull座標 (b,d)）とstep 5の m0=7+2b+2d が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式の構造的帰結。c==b がcensusで観測された格子関係だったのに対し、本項は c!=b の文法が退化することを有限実験で開示の上、族の定義として採用。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（cap差の因数分解 20m-inc=2[(7-2b-d)m+(b+d+2)(b+d+3)] から death_m=floor((b+d+2)(b+d+3)/(2b+d-7))+1）。K2331 step 2の146/146観測のこのテンプレート分（21 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334 67-rayテンプレートと同じ。新たにDomの r_minus_s リンクを初使用（L4aの条件付きmerge解決）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "K2334（67-rayテンプレート）に続く3つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成帰納+inc望遠鏡+norm恒等式+cap代数）。相違点: (1) K2334の(2,2)ループとK2332の(1,1)ループはmergeが無条件だったのに対し、本項の(1,2)ループはwandering singletonのmergeがt=b-1でのみ起きる条件付きmerge（L4a/L4b分割+Dom r_minus_sで解決）、(2) K2334は2つの1点可視singletonを持ったのに対し本項は1点windowが全称的に存在しない（D3b）。累計で97/226 clean ray・83本中37本のimmortal rayが証明済みに。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き6+4b+2dで9本（(1,1)..(1,5),(2,1)..(2,3),(3,1)・傾き12,14,16,18,20）を担当し、この9本の不滅性が観測から全称証明へ昇格。残り46本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214/scripts/l3_b4t30.py
    role: verifier
    note: "証明スクリプト（B4T30PROOF_OK checks=5,570、2回実行byte-identical、約0.9秒）。L1-L6/E1/E2段階補題（4変数MP環(m,r,d,s)=(m,b,d,t)・corner oracle・L4aでDom r_minus_s初使用）・D1-D3恒等式・D3b no-singleton整数代数・9ペア不滅oracle証明・1,266 windowedペア死亡点sweep（うち1,245は空window）・R1 replay 4,760点+edge 140点+stall 140点・R2 census biconditional 44,200点（m0<=110の全(b,d)）・R3 published b4-logとの30グループtie-in。依存はpin済みpublished blob（0930z q20_extract/pair_push_family、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214/output/b4t30_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ9件・R1/R2/R3統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214/output/l3_b4t30_stdout.txt
    role: output
    note: "記録された実行stdout（1回目・2回目とbyte-identical確認済み・stderrも同一）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ（L1-L6の不変式とmerge構造・条件付きmergeのr_minus_s解決の明示的記述・合成帰納・D3b no-singleton代数・可視性双条件の意味論的議論の開示）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット4ファイルと依存blob（0930z scripts 2本・1145z b4-log.json）のsha256 pin。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの第2位の族（30 ray・全229 ray/quasiの13%）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1) を1回、(1,2) を b 回（(0,1)と同数——census格子関係 c==b を族の定義とする）、(1,1) を1回、(2,2) を d 回（各pushは現在状態のブロックindex (i,j) に作用）。c!=b の文法は退化する（block消滅・別レジーム）ことを有限実験で開示済みで、本項の範囲外。

## 先行結果との関係

- K2331 step 3はこのテンプレートの閉形式（state端点・inc）をcensus可達メンバー上でfitにより確定していた（computed・hull座標系）。本項はその全称昇格: 補題L1-L6がm>=m0で文法replayを記号的に再現し、閉形式が多項式恒等式として証明された。
- K2331 step 5の自然定義域法則（30 rayテンプレートは m>=7+2b+2d）とcensus端法則（mlo==m0）のうち、このテンプレート分がE2（block2長恒等式）で構造化された。
- K2333のimmortality conjectureはこのテンプレート（9/83本）で証明された。K2334と合わせ37/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分21本が全称証明に含まれる。死亡分子の因数分解形 (b+d+2)(b+d+3) がcap代数の帰結として得られた。

## 対象範囲

すべての b>=1, d>=1, m>=2b+2d+7（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<2b+2d+7 では F は妥当な状態ではなく（block2長が負）、m=m0-1 では文法は完走するが3ブロック退化状態に到達し（E1）、m=m0-2 では最終pushが x==y 衝突で停滞する（R1b有限確認）。m0-2未満の挙動は本項の範囲外。c!=b の文法も範囲外（退化・開示済み）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L6 はすべて4変数MP環（m,b,d,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334テンプレート）。各補題は有効性・衝突回避・inc>=4・apply像一致・到達状態の恒等式を証明。(1,2)ループは条件付きmergeを含み、非mergeループL4a（domain link b>=t+2 を Dom r_minus_s で表現——この機能の初使用）とmerge push L4b（t:=b-1代入・adjacency無条件）に分割して解決された。E1はm=m0-1の退化補題、E2はblock2長恒等式。
2. 合成帰納: L1-L6の適用domainの最悪corner（L6のt=d-1でm>=2b+2d+7）が大域domain m0とちょうど一致（tight）。L4aの最悪cornerはt=b-2でm>=2b+4、L4bはm>=2b+5、L5はm>=2b+7で、すべて大域domain（m>=2b+9以上）に含まれる。
3. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
4. cap代数 D3: 20m-inc=2[(7-2b-d)m+(b+d+2)(b+d+3)] が多項式恒等式。2b+d<=7の9ペアは各々oracleで全m>=m0にわたり非負（ペア毎の全称証明・計9本）。2b+d>=8の死亡点は恒等式の整数論として厳密（sweepは開示済みの有限確認。1,266 windowedペア中1,245は空window=不可視）。
5. D3b no-singleton代数（全称）: 1点window条件 62-(s+b)<W<=55（W=3b^2+4bd+d^2-5b-12d）が全b,d>=1で空。(i) b>=5: corner W(5,1)-55=4>0 かつ W(b+1,d)-W(b,d)=6b+4d-2>0・W(b,d+1)-W(b,d)=4b+2d-11>0（b>=5で正）という正の整数増分、(ii) d>=13: W>=d^2-8d-2>55、(iii) 残り b∈[1,4],d∈[1,12] の厳密検査で0。よって全windowedペアは不可視またはwindow長>=2。
6. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 4,760点（完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 140点（m0-1で3ブロック状態到達・最終inc 4）+stall 140点（m0-2でx==y衝突）、R2 公開q20_extract.bfsによるcensus biconditional 44,200点（m0<=110の全(b,d)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視1,219状態・可視ペアちょうど30・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（30正準グループが可視(b,d)集合と完全一致・mlo==m0・c==b・inc係数==閉形式・mhi==予言・連続性・singleton 0）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟹ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334 R2と同じ開示）。
- 対象はこの1テンプレートのみ（c==b族）。83本のimmortal rayの残り46本（他43テンプレート）・3 quasi ray・26 singletonのうち24本は未証明。immortality conjecture全体はopen。
- c!=b の文法の退化は有限実験による開示であって証明ではない。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
