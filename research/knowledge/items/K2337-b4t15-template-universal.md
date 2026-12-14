---
id: K2337
title: "定理（15-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e の全称記号証明）: 任意の b>=1, e>=1（census格子関係 c=d=b を族の定義として採用・K2335 precedent）, m>=3b+2e+9 で文法 T(b,e) が W(m) 上で完走（skipなし）し F(b,e,m)=((-1-b,1-b),(2,2+e),(4+e,m-5-3b-e),(m-3-3b-e,4m)) に厳密到達すること。総incは (8+6b+2e)m+(-6b^2-6be-2e^2-24b-14e-24)（ステップinc: seed 2m・各(0,1) push 2m・第1(1,1) push 2m-2b-4・第1ループ各(1,2) push 2m-2b-4・第2(1,1) push 2m-4b-8・第2ループ各(1,2) push 2m-4b-8・第3(1,1) push 2m-6b-12・第t番(2,2) push 2m-6b-4t-16・全ステップinc>=4）。cap差がこのテンプレートでは因数分解形でなく 20m-inc=2[(6-3b-e)m+(3b^2+3be+e^2+12b+7e+12)] で、切片 Q=3b^2+3be+e^2+12b+7e+12 は有理数上分解不能（斉次2次部 3b^2+3be+e^2 の判別式 9-12=-3 が非平方。eについての判別式 -3b^2-6b+1<0 (b>=1)・bについての判別式 -3e(e+4)<0 (e>=1)。K2334/K2335/K2336の因数分解型 20m-inc=2[(m線形)(b,d線形)] と対照的な、cap代数の初の非分解型）。帰結: 3b+e<=6 の3ペア (1,1),(1,2),(1,3)（inc傾き16,18,20）は全 m>=m0 で可視（不滅。傾き 2(6-3b-e)>=0・切片 2Q>0 の一行全称代数で証明、ペア毎oracle証明も併用。K2333の83本のimmortal rayのうち3本が証明済みに昇格し、K2334の28本・K2335の9本・K2336の12本と合わせ累計52/83）、3b+e>=7 は m<=Q/(3b+e-6) まで可視で death_m=floor(Q/(3b+e-6))+1（K2330 R5死亡法則のこのテンプレートでの全称証明）。window分類（D3b全称整数代数）: G(b,e)=Q-m0(3b+e-6)=-6b^2-6be-e^2+3b+10e+66 とおくと window=[m0,m0+floor(G/(3b+e-6))]・非空⟺G>=0・長さfloor(G/(3b+e-6))+1・1点window⟺0<=G<3b+e-6。Gはbについて厳密減少で G(4,e)=-e^2-14e-18<0 が b>=4 を全滅させ、b∈{1,2,3}の厳密表から windowedペアはちょうど15本（b=1: e∈[4,10]・b=2: e∈[1,6]・b=3: e∈[1,2]・全m0<=110）で、うち1点windowはちょうど3本 (1,10)@m0=32・(2,6)@m0=27・(3,2)@m0=22（G=3,0,1。singletonのcap差は2Gと厳密一致: inc 634 vs cap 640・540==540・438 vs 440）。よってテンプレートの m<=110 census足跡は15 ray（3 immortal+12 windowed）+3 singleton=18正準グループに完全確定し、published b4-logの3 singletonがcap代数の構造的帰結であることが確定（K2334のdeath=m0+1型2本・K2335の0本・K2336のG=0型2本に続き、G>0型2本+G=0型1本の混在という4つ目のsingletonパターン）。新技法: (1) 2つの(1,2)^bループが各々「非mergeループ(L4a/L7a, Dom r_minus_s=2) + 最終merge(L4b/L7b)」で解決され、同一条件付きmergeリンクの2回使用は初（L4bはsingleton -b と m-2b を、L7bは 1-b と m-2-3b をmergeし3ブロック状態へ）。(2) m=m0-1 ではblock2消滅の3ブロック状態 ((-1-b,1-b),(2,e+2),(e+5,4m)) に完走（E1・最後のinc 4・Fには非到達）、m=m0-2 ではblock2が点(e+3,e+3)に退化してx==y停滞（E1b・K2335と同じ停滞パターンがL9 margin t=e-2 でちょうど0（tight）に構造化）。Fが妥当なブロック状態なのは m>=3b+2e+9 のときかつそのときに限る（E2: block2長恒等式 m-3b-2e-9。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, window-classification, singleton-structure, irreducible-cap-algebra]
aliases: [b4t15-template-universal, 15-ray-template-proof, l3-b4t15-1400z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が45族テンプレートの第4位として特定した (0,0),(0,1),(1,1),(1,2),(1,1),(1,2),(1,1),(2,2)（15 ray・可変count位置4つ (b,c,d,e)・hull座標でcensus格子関係 c=d=b）の全称証明。step 3の閉形式 inc=(8+6b+2e)m+(-6b^2-6be-2e^2-24b-14e-24)（hull座標・c=d=b制約下）とstep 5の m0=9+3b+2e（b4fam5の線形形式 consts/coeffs [3,0,0,2] と一致）が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-3b-2e-9 の構造的帰結（18/18グループ・singleton含む）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(6-3b-e)m+Q] から death_m=floor(Q/(3b+e-6))+1）。K2331 step 2の146/146観測のこのテンプレート分（12 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334/K2335/K2336テンプレートと同じ。K2335が初導入した条件付きmergeループのDom r_minus_sリンクを2つのループ（L4a/L4b・L7a/L7b）で使用。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く4つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成帰納+inc望遠鏡+norm恒等式+cap代数）。K2334/35/36のcap差はすべて因数分解形だったのに対し本項は初の非分解型（切片が有理数上分解不能）で、不滅・死亡・window解析が未分解のm線形ブラケット上で直接走る。singleton構造は4テンプレートで4パターン（K2334: death=m0+1型2本・K2335: 0本・K2336: G=0型2本・本項: G>0型2本+G=0型1本の混在）。"
  - type: related
    target: K2335
    note: "条件付きmergeループ（Dom r_minus_sリンク）を初導入したテンプレート。本項は同一リンクを2ループで使用（初の2回使用）。m0-2でのx==y停滞はK2335と同型だが、本項ではL9 margin t=e-2 がちょうど0（tight）に構造化されている点が厳密化。c=d=bの格子関係はK2335のc==bと同様に族定義+R4有限開示（72 off-lattice文法: 63停滞・9族外完走・0がF到達・loop-1 mergeはt=b-1でc非依存に発火）。"
  - type: related
    target: K2336
    note: "直前のテンプレート全称証明（18 ray）。相違点: (1) K2336はくさびd<=b-1をW2で構造的定理に昇格したのに対し本項のc=d=bは族定義+有限開示のまま、(2) K2336のm0-2はregime exit（停滞なし）だったのに対し本項はx==y停滞、(3) K2336は2ループなし（単一(1,2)ループ）だったのに対し本項は2つの条件付きmergeループ、(4) singletonはK2336の2本（G=0型）に対し本項3本（混在型）。累計で226 clean ray中130 ray・83本中52本のimmortal rayが証明済みに。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き8+6b+2eで3本（(1,1),(1,2),(1,3)・傾き16,18,20）を担当し、この3本の不滅性が観測から全称証明へ昇格。残り31本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214/scripts/l3_b4t15.py
    role: verifier
    note: "証明スクリプト（B4T15PROOF_OK checks=3,617、2回実行byte-identical、約25秒）。L1-L9段階補題（4変数MP環(m,r,d,s)=(m,b,e,t)・corner oracle・2つの条件付きmergeループをDom r_minus_sリンクで解決）・E1/E1b/E2 edge補題・D1-D4恒等式・D3b window分類整数代数（Gのb減少性+G(4,e)<0によるb>=4全滅+b∈{1,2,3}厳密表・全称）・3ペア不滅oracle証明+一行全称代数・windowedペア死亡点sweep・R1 replay 4,760点+R1b edge 140点+stall 140点・R2 census biconditional 27,353点（m0<=110の全(b,e)・可視515状態・可視ペアちょうど18・D3bと一致・0不一致）・R3 published b4-logとの18グループtie-in（15 ray+3 singleton・mlo==m0 18/18・c=d=b・singleton cap差==2G (6/0/2)）・R4 off-lattice probe 72文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214/output/b4t15_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ13件・R1/R2/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214/output/l3_b4t15_stdout.txt
    role: output
    note: "記録された実行stdout（1回目・2回目とbyte-identical確認済み・stderrも同一）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ（非分解cap代数の意味論・2つの条件付きmergeループ・合成のtight性（L9 corner t=e-1がm0と一致・margin 0）・E1/E1b edge構造・D3b window分類・可視性双条件の意味論的議論の開示）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット5ファイルと依存blob（0930z scripts 2本・1145z b4-log.json）のsha256 pin。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの第4位の族（15 ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を b 回、(1,1)、(1,2) を b 回、(1,1)、(2,2) を e 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義域は b>=1, e>=1 で、census hull座標 (b,c,d,e)（2つの(1,2)ループのcount c,d と(2,2)のcount e）についての格子関係 c=d=b を族の定義として採用（K2335のc==b precedentと同じ認識論的位置づけ・off-latticeはR4有限probeで開示）。

## 先行結果との関係

- K2331 step 3はこのテンプレートの閉形式（state端点・inc）をcensus可達メンバー上でfitにより確定していた（computed・hull座標系）。本項はその全称昇格: 補題L1-L9がm>=m0で文法replayを記号的に再現し、閉形式が多項式恒等式として証明された。
- K2331 step 5の自然定義域法則（15 rayテンプレートは m>=9+3b+2e）とcensus端法則（mlo==m0）のうち、このテンプレート分がE2（block2長恒等式 m-3b-2e-9）で構造化された。
- K2333のimmortality conjectureはこのテンプレート（3/83本）で証明された。K2334・K2335・K2336と合わせ52/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分12本が全称証明に含まれた。
- published b4-logの3つのsingletonグループ (1,10)@m=32・(2,6)@m=27・(3,2)@m=22（26 singletonのうち3本）が、cap代数の帰結として全称的に決定された。4テンプレートのsingleton構造が4パターン（K2334: death=m0+1型2本、K2335: 0本、K2336: G=0型2本、本項: G>0型2本+G=0型1本の混在）確定した。

## 対象範囲

すべての b>=1, e>=1, m>=3b+2e+9（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<3b+2e+9 では F は妥当な状態ではなく（E2: block2長 m-3b-2e-9）、m=m0-1 では文法は完走するがblock2消滅の3ブロック退化状態に到達し（E1）、m=m0-2 ではblock2が単点 (e+3,e+3) に退化してx==y停滞する（E1b・L9 margin t=e-2 がちょうど0でtight）。off-lattice文法 (c,d)≠(b,b) は範囲外（R4有限開示: loop-1 mergeはt=b-1でc非依存に発火し族レジームを離れる）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L9 はすべて4変数MP環（m,b,e,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334/K2335/K2336テンプレート）。L1-L4bはK2335と同一の状態族（B(t), E(t), M(b)）で同一の条件付きmergeループ解決、L5-L9は新状態族（N2(t), P2, Q(t)）で、第2ループL7a/L7bが同一Dom r_minus_sリンクで解決される（条件付きmergeループの2回使用は初）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(6-3b-e)m+Q]（Q=3b^2+3be+e^2+12b+7e+12）が多項式恒等式。Qは有理数上分解不能（斉次2次部の判別式-3が非平方・e方向判別式-3b^2-6b+1<0・b方向判別式-3e(e+4)<0）で、K2334/35/36の因数分解型と対照的な初の非分解型。3b+e<=6の3ペアは傾き2(6-3b-e)>=0・切片2Q>0の一行全称代数で不滅（ペア毎oracle証明3本も併用）。3b+e>=7の死亡点は恒等式の整数論として厳密（death_m=floor(Q/(3b+e-6))+1）。
4. D3b window分類（全称）: G=Q-m0(3b+e-6)=-6b^2-6be-e^2+3b+10e+66。window=[m0,m0+floor(G/(3b+e-6))]・非空⟺G>=0・1点⟺0<=G<3b+e-6。Gはbについて厳密減少、G(4,e)=-e^2-14e-18<0がb>=4を全滅、b∈{1,2,3}の厳密表からwindowedペアちょうど15本・1点windowちょうど3本 (1,10),(2,6),(3,2)（G=3,0,1・singleton cap差==2G厳密一致: 634/640, 540==540, 438/440）。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 4,760点（b∈[1,10], e∈[1,14], m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 140点（m0-1で3ブロック状態到達・最後のinc 4）+stall 140点（m0-2でx==y停滞）、R2 公開q20_extract.bfsによるcensus biconditional 27,353点（m0<=110の全(b,e)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視515状態・可視ペアちょうど18（15 multi-point+3 singleton・D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（18正準グループ=15 ray+3 singletonが可視(b,e)集合と完全一致・mlo==m0 18/18（singletonはm0そのものに位置）・c=d=b・inc==閉形式・singleton cap差==2G (6/0/2)・mhi==予言（immortal 110/windowed death-1/singleton m0）・連続性）、R4 off-lattice probe 72文法（(b,c,d,e)∈[1,3]^4・(c,d)≠(b,b)・63停滞・9族外完走・0がF到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟹ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334 R2・K2335 R2・K2336 R2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り31本（他41テンプレート相当）・3 quasi ray・26 singletonのうち19本は未証明。immortality conjecture全体はopen。
- off-lattice文法 (c,d)≠(b,b) のレジームは本項の範囲外（有限実験で開示済み）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
