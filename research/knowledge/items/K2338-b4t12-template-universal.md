---
id: K2338
title: "定理（12-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d の全称記号証明）: 任意のくさび b>=d+1>=2（census格子関係 c=f を族の定義として採用）, m>=b+2d+7 で文法 T(b,d) が W(m) 上で完走（skipなし）し F(b,d,m)=((-1-b,-1-b),(-d,1-d),(3,m-b-2d-4),(m-b-2d-2,4m)) に厳密到達すること。総incは (6+2b+4d)m-(d+1)(4b+2d+12)（ステップinc: seed 2m・各(0,1) push 2m・(1,1) push 2m-2b-4・各(1,2) push 2m-2b-4（t非依存）・(2,2) pushと各(2,3) push 2m-2b-2d-8（(2,3)はd回・t非依存）・全ステップinc>=4）。cap差がこのテンプレートではSEMI-FACTORED形 20m-inc=2[(7-b-2d)m+(d+1)(2b+d+6)] で、切片 Q=(d+1)(2b+d+6) は線形因数に分解するが括弧全体は分解しない（7-b-2dはQを割らない: b=7-2dでのQの値は(d+1)(20-3d)で非零・d=1で34。K2334/K2335/K2336の完全分解型・K2337の完全非分解型に続く第3のcapパターン）。帰結: b+2d<=7 の5ペア (2,1),(3,1),(3,2),(4,1),(5,1) は全 m>=m0 で可視（不滅。傾き 2(7-b-2d)>=0・切片 2Q>0（2bd+d^2+2b+7d+6の全モノミアルがb,d>=1で正）の一行全称代数で証明、ペア毎oracle証明も併用。K2333の83本のimmortal rayのうち5本が証明済みに昇格し、K2334の28本・K2335の9本・K2336の12本・K2337の3本と合わせ累計57/83）、b+2d>=8 は m<=Q/(b+2d-7) まで可視で death_m=floor(Q/(b+2d-7))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・m0<=110の全1,712 windowedくさびペアで死亡点厳密検証済み）。window分類（D3b全称整数代数）: G(b,d)=Q-m0(b+2d-7)=-b^2-2bd+2b-3d^2+7d+55 とおくと window=[m0,m0+floor(G/(b+2d-7))]・非空⟺G>=0・1点window⟺0<=G<b+2d-7。Gはbについて厳密減少（増分 -2b-2d+1<0）・くさび上dについても厳密減少（増分 -6d+4-2b<0）で、G(8,d)=-3d^2-9d+7<0 が b>=8 を全滅させ、b∈{2..7}の厳密表から windowedペアはちょうど7本（(4,2) len34・(4,3) len6・(5,2) len12・(5,3) len2・(6,1) len24・(6,2) len4・(7,1) len6・全m0<=110）で、1点windowは全称的に存在しない（最近傍 (5,3) は G=4=D で長さちょうど2）。よってテンプレートのオン格子 m<=110 census足跡は12 ray（5 immortal+7 windowed）・オン格子singleton 0に完全確定し、published b4-logのテンプレート16グループのうち残る4 singletonは c≠f のオフ格子（f=2<c・(4,3,2)@m0=15・(5,3,2)@16・(6,3,2)@17・(5,4,2)@17）で族外（K2337の3 singletonが構造的オン格子帰結だったのと対照的な、初のオフ格子singletonテンプレート・R4有限開示）。新技法: (1) (2,3)ループのno-mergeリンクがループ自身のカウントに相対（d_minus_s・DomWDプラン——wedge b>=d+1 と d>=t+2 の合成。ループ変数tがループのカウントdに相対のno-merge条件を持つのは初で、最終mergeはt=d-1で恒等式 1-d<=-d+1 のtight adjacency）。(2) くさび関係 b>=d+1 がW2により構造的定理（d>=bならFのblock0/block1 gap b+1-d<=1 がm非依存に妥当性を壊す。K2336のくさびと同じ認識論的向上）。(3) m=m0-1 ではblock3消滅の3ブロック状態 ((-1-b,-1-b),(-d,1-d),(4,4m)) に完走（E1・最後のinc 2d+4・Fには非到達）、m=m0-2 では停滞せず2ケース（d=1: (2,2) pushの退化・d>=2: t=d-2 pushの退化）が同一の4ブロック状態 Y=((-1-b,-1-b),(-d,-d),(2-d,2-d),(4,4m)) に収束し、最終pushでregime exit状態 X=((-1-b,-1-b),(-d,1-d),(4,4m-1),(4m+1,4m+1)) に到達（E1b・最後のinc 8m+2d-2・marginはd=1・d=2・t=d-3でtight。K2337のx==y停滞と対照的な二ケース収束は初）。Fが妥当なブロック状態なのは m>=b+2d+7 かつくさびのときかつそのときに限る（E2+W2: block2長恒等式 m-b-2d-7。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結・12/12）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, window-classification, singleton-structure, semi-factored-cap-algebra, loop-relative-merge-link]
aliases: [b4t12-template-universal, 12-ray-template-proof, l3-b4t12-1430z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が45族テンプレートの第5位として特定した (0,0),(0,1),(1,1),(1,2),(2,2),(2,3)（12 ray・可変count位置4つ (b,c,d,f)・hull座標でcensus格子関係 c=f・くさび b>=d+1）の全称証明。step 3の閉形式 inc=(6+2b+4d)m-(d+1)(4b+2d+12)（hull座標・c=f制約下）とstep 5の m0=7+b+2d が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-b-2d-7 の構造的帰結（12/12 ray・オン格子singleton 0）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(7-b-2d)m+Q] から death_m=floor(Q/(b+2d-7))+1）。K2331 step 2の146/146観測のこのテンプレート分（7 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334/K2335/K2336/K2337テンプレートと同じ。DomW（くさび）・DomWD（くさび+d_minus_s）はpublished Domのサブクラス実装（blob無改変）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く5つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成帰納+inc望遠鏡+norm恒等式+cap代数）。cap差のパターンは3種に拡大: K2334/35/36の完全分解型・K2337の完全非分解型・本項のSEMI-FACTORED型（切片は分解するが括弧全体はしない）。1点window構造も3パターン目: K2334のdeath=m0+1型2本・K2336/K2337のG=0/G>0型に対し本項は全称的非存在（0本・K2335と同数だが代数的証明）。"
  - type: related
    target: K2335
    note: "census格子関係を族の定義に採用した最初のprecedent（c==b）。本項はc=fで同じ位置づけ（12 census ray全てc=f・off-latticeはR4有限開示: 58文法・0停滞・58族外完走・0がF到達）。1点windowの全称的非存在はK2335と同様だが、本項は最近傍(5,3)のG=4=Dという境界ケースの特定つき。"
  - type: related
    target: K2336
    note: "くさび形定義域を持つ直前のテンプレート（18 ray・d<=b-1）。本項もくさび b>=d+1 をW2で構造的定理に昇格（gap b+1-d<=1 がm非依存）。相違点: (1) K2336のm0-2は二ケースなしのregime exitだったのに対し本項は2ケースがYに収束する二ケース収束、(2) K2336のcapは完全分解型だったのに対し本項はSEMI-FACTORED型、(3) K2336の2 singleton（G=0型オン格子）に対し本項の4 singletonはオフ格子（c≠f）で族外。"
  - type: related
    target: K2337
    note: "直前のテンプレート全称証明（15 ray）。相違点: (1) cap代数はK2337の完全非分解型に対し本項はSEMI-FACTORED型（第3パターン）、(2) K2337のm0-2はx==y停滞だったのに対し本項は二ケース収束のregime exit（停滞なし）、(3) K2337の3 singletonは構造的オン格子帰結だったのに対し本項の4 singletonはオフ格子族外（初のオフ格子singletonテンプレート）、(4) K2337は同一r_minus_sリンクの2回使用だったのに対し本項は初のループ相対no-mergeリンク（d_minus_s）。累計で226 clean ray中142 ray・83本中57本のimmortal rayが証明済みに。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き6+2b+4dで5本（(2,1)傾き14・(3,1)16・(4,1)18・(3,2)20・(5,1)20——b+2d<=7のくさびペア）を担当し、この5本の不滅性が観測から全称証明へ昇格。残り26本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214/scripts/l3_b4t12.py
    role: verifier
    note: "証明スクリプト（B4T12PROOF_OK checks=7,175、2回実行byte-identical、約20秒）。L1-L7段階補題（4変数MP環(m,r,d,s)=(m,b,d,t)・corner oracle・(2,3)ループを新d_minus_sリンク（DomWD）で解決・最終mergeはtight恒等式）・E1/E1b/E2 edge補題（E1bは二ケース収束）・W1/W2くさび妥当性・D1-D4恒等式・D3 cap代数（SEMI-FACTORED非分解証明つき）+5ペア不滅oracle証明+一行全称代数・D3b window分類整数代数（Gのb/d減少性+G(8,d)<0によるb>=8全滅+b∈{2..7}厳密表・1点window全称的非存在・全称）・windowedペア死亡点sweep（m0<=110全1,712ペア）・R1 replay 2,244点+R1b edge 66点+exit 66点・R2 census biconditional 58,939点（m0<=110の全くさび(b,d)・可視579状態・可視ペアちょうど12・D3bと一致・0不一致）・R3 published b4-logとの16グループtie-in（12オン格子ray+4オフ格子singleton・mlo==m0 12/12・inc==閉形式・mhi==予言・連続性）・R4 off-lattice probe 58文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214/output/b4t12_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ12件・R1/R2/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214/output/l3_b4t12_stdout.txt
    role: output
    note: "記録された実行stdout（1回目・2回目とbyte-identical確認済み・stderrも同一）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ（SEMI-FACTORED cap代数の意味論・ループ相対no-mergeリンク・構造的くさび・二ケース収束edge構造・合成のtight性（L7 cornerがm0と一致・margin 0）・D3b window分類・可視性双条件の意味論的議論の開示）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット5ファイルと依存blob（0930z scripts 4本・1145z b4-log.json）のsha256 pin。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの第5位の族（12 ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を d 回、(2,2)、(2,3) を d 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義域はくさび b>=d+1>=2 で、census hull座標 (b,c,d,f)（(1,2)ループのcount c と(2,3)ループのcount f）についての格子関係 c=f（共通値をdと書く）を族の定義として採用（K2335のc==b・K2337のc=d=bと同じ認識論的位置づけ・off-latticeはR4有限probeで開示）。くさびはW2により構造的定理（族定義ではなく帰結）。

## 先行結果との関係

- K2331 step 3はこのテンプレートの閉形式（state端点・inc）をcensus可達メンバー上でfitにより確定していた（computed・hull座標系）。本項はその全称昇格: 補題L1-L7がm>=m0で文法replayを記号的に再現し、閉形式が多項式恒等式として証明された。
- K2331 step 5の自然定義域法則（12 rayテンプレートは m>=7+b+2d）とcensus端法則（mlo==m0）のうち、このテンプレート分がE2（block2長恒等式 m-b-2d-7）で構造化された。
- K2333のimmortality conjectureはこのテンプレート（5/83本）で証明された。K2334・K2335・K2336・K2337と合わせ57/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分7本が全称証明に含まれた。
- published b4-logのテンプレート16正準グループのうち4 singletonはc≠fのオフ格子（f=2<c）で族外であることが確定した（K2337の3 singletonが構造的オン格子帰結だったのと対照的な、初のオフ格子singletonテンプレート）。1点windowはこのテンプレートでは全称的に存在しない（最近傍(5,3)はG=4=Dで長さ2）。

## 対象範囲

すべてのくさび b>=d+1>=2, m>=b+2d+7（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<b+2d+7 では F は妥当な状態ではなく（E2: block2長 m-b-2d-7）、m=m0-1 では文法は完走するがblock3消滅の3ブロック退化状態に到達し（E1）、m=m0-2 では停滞せず二ケース収束ののちregime exit状態Xに到達する（E1b・marginはd=1・d=2・t=d-3でtight）。くさび外（d>=b）ではFはいかなるmでも妥当でない（W2・m非依存）。off-lattice文法 c≠f は範囲外（R4有限開示: (1,2) mergeはt=b-1でc非依存に発火し、(2,3) mergeはf=cを要求する）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L7 はすべて4変数MP環（m,b,d,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334-K2337テンプレート）。L1-L4はK2336/K2337と同一の状態族（B(t), E(t)）で(1,2)ループは同一r_minus_sリンク、L5-L7は新状態族（5ブロックQ(t)）で、(2,3)ループが新d_minus_sリンク（DomWD——ループ変数がループ自身のカウントに相対のno-merge条件を持つのは初）、最終merge L7はt=d-1でのtight恒等式 1-d<=-d+1 で定義域角落点がちょうどm0（margin 0）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(7-b-2d)m+Q]（Q=(d+1)(2b+d+6)）が多項式恒等式。Qは線形因数に分解するが括弧全体は分解しない（7-b-2dはQを割らない: b=7-2dでQ=(d+1)(20-3d)≠0・d=1で34）——K2334/35/36の完全分解型・K2337の完全非分解型に続く第3のcapパターン（SEMI-FACTORED型）。b+2d<=7の5ペアは傾き2(7-b-2d)>=0・切片2Q>0（正モノミアル代数）の一行全称代数で不滅（ペア毎oracle証明5本も併用）。b+2d>=8の死亡点は恒等式の整数論として厳密（death_m=floor(Q/(b+2d-7))+1・m0<=110の全1,712 windowedペアで検証）。
4. D3b window分類（全称）: G=Q-m0(b+2d-7)=-b^2-2bd+2b-3d^2+7d+55。window=[m0,m0+floor(G/(b+2d-7))]・非空⟺G>=0・1点⟺0<=G<b+2d-7。Gはbについて厳密減少（-2b-2d+1<0）・くさび上dについても厳密減少（-6d+4-2b<0）、G(8,d)=-3d^2-9d+7<0がb>=8を全滅、b∈{2..7}の厳密表からwindowedペアちょうど7本・1点windowの全称的非存在（最近傍(5,3): G=4=D・長さ2）。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 2,244点（b∈[2,12], d∈[1,min(b-1,11)], m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 66点（m0-1で3ブロック状態到達・最後のinc 2d+4）+exit 66点（m0-2でregime exit状態X到達・最後のinc 8m+2d-2・停滞0）、R2 公開q20_extract.bfsによるcensus biconditional 58,939点（m0<=110の全くさび(b,d)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視579状態・可視ペアちょうど12（D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（16正準グループ=12オン格子ray+4オフ格子singleton・可視(b,d)集合と完全一致・mlo==m0 12/12・inc==閉形式・mhi==予言（immortal 110/windowed death-1）・連続性・4 singletonはc≠fで記録）、R4 off-lattice probe 58文法（(b,c,f)∈[1,4]^3・NOT(c=f and b>=c+1)・0停滞・58族外完走・0がF到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟹ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334-K2337 R2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り26本（他40テンプレート相当）・3 quasi ray・26 singletonのうち22本は未証明。immortality conjecture全体はopen。
- off-lattice文法 c≠f（4 singletonを含むf<cレジーム）は本項の範囲外（有限実験で開示済み）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
