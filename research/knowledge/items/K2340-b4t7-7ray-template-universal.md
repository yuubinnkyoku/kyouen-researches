---
id: K2340
title: "定理（7-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d,(2,2),(2,3)^d の全称記号証明）: 任意のくさび b>=d+1>=2（census格子関係 c=d=f を族の定義として採用・K2335/K2338/K2339 precedent）, m>=m0=b+3d+9（K2331 step 5のdomain law 9+b+3dと一致）で文法 T(b,d) が W(m) 上で完走（skipなし）し G(b,d,m)=((-1-b,-1-b),(-d,2-d),(4,m-b-3d-5),(m-b-3d-3,4m)) に厳密到達すること。総incは (2b+6d+8)m-6bd-6b-6d^2-30d-24（ステップinc: seed 2m・各(0,1) push 2m・(1,1) push 2m-2b-4・各(1,2) push 2m-2b-4・第1(2,2) pushと第1(2,3) push各d回 2m-2b-2d-8・第2(2,2) pushと第2(2,3) push各d回 2m-2b-4d-12——全ループでper-step incがt非依存・全ステップinc>=4）。cap差が完全分解形 20m-inc=2[(6-b-3d)m+3(d+1)(b+d+4)]（切片が線形因数 (d+1)(b+d+4) に分解——K2334/K2335/K2336の完全分解パターンがK2337/K2339の完全非分解型・K2338のSEMI-FACTORED型を経て回帰。死亡法則は半分の切片 Q=3(d+1)(b+d+4) を使用）。帰結: b+3d<=6 はちょうど2ペア (2,1),(3,1) のみで全 m>=m0 で可視（不滅——傾き 2(6-b-3d)>=0・切片 6(d+1)(b+d+4)>0（Qの全モノミアルがb,d>=1で正）の一行全称代数+ペア毎oracle。K2333の83本のimmortal rayのうち2本が証明済みに昇格し、K2334の28本・K2335の9本・K2336の12本・K2337の3本・K2338の5本・K2339の1本と合わせ累計60/83）、b+3d>=7 は m<=Q/(b+3d-6) まで可視で death_m=floor(Q/(b+3d-6))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・m0<=110の全1,223 windowedペアで死亡点厳密検証済み・うち1,218は空window）。window分類（D3b全称整数代数）: G(b,d)=Q-m0(b+3d-6)=-b^2-3bd-6d^2+6d+66 とおくと window=[m0,m0+floor(G/(b+3d-6))]・非空⟺G>=0・1点window⟺0<=G<b+3d-6。Gはbについて（増分-2b-3d-1<0）・dについて（増分-3b-12d<0）厳密減少で、G(7,d)=-6d^2-15d+17<0 が b>=7 を全滅させ、くさび角落点 G(d+1,d)=-10d^2+d+65<0 が d>=3 を全滅させ、d∈{1,2}の厳密表から windowedペアはちょうど5本（(4,1) 長さ39・(5,1) 長さ14・(6,1) 長さ5・(3,2) 長さ10・(4,2) 長さ4・全m0<=110）で、1点windowは全称的に存在しない（最近傍 (4,2) は G=14=3.5*D）。よってテンプレートのオン格子 m<=110 census足跡は7 ray（2 immortal+5 windowed）・singleton 0・off-latticeグループ0に完全確定し、published b4-logのテンプレート7グループは全てray（c=d=f・くさび内）でcensus可視集合と厳密一致（K2339と同じperfect match grade・K2338の4オフ格子singletonと対照）。新技法: (1) ループ相対no-mergeリンク d_minus_s（d>=t+2・DomWD）の2回使用——第1(2,3)ループ（L6・徘徊singleton (1-t,1-t) がblock1 (-d,-d) にmergeするのは t>=d-1 のみ）と第2(2,3)ループ（L9・徘徊singleton (2-t,2-t) がblock1 (-d,1-d) にmergeするのは t>=d-1 のみ）を同一リンクで守備——ループ相対リンクが同一文法の2ループを守備するのは初（K2338の1ループ・K2339のr_minus_s 3回使用と対照的）。(2) 両最終merge（L7・L10）は隣接恒等式（1-d=-d+1・2-d=(1-d)+1）でTIGHT。(3) m=m0-1=b+3d+8 では最終(2,3) pushがblock3（singleton (4,4)）を消滅させ3ブロック状態 ((-1-b,-1-b),(-d,2-d),(5,4m)) に完走（E1・最後のinc 2d+4・Gには非到達・L9 margin t=d-2 がちょうど0でTIGHT——最後の非merge pushが自身の定義域角落点で走る）、m=m0-2=b+3d+7 では停滞せず（E1b・K2336/K2338型・K2337/K2339のx==y停滞と対照）2ケースが Y=((-1-b,-1-b),(-d,1-d),(3-d,3-d),(5,4m)) に収束（d=1: 第2(2,2) pushがblock2 (3,4) を空化しsingleton (5,5) がblock3 (6,4m) にmerge・d>=2: L8 margin d-2>=0（d=2でtight）とL9 pushes t=0..d-3（margin d-t-3>=0・t=d-3でtight）の後 t=d-2 のpushがblock3 singleton (4,4) を空化）し、最終pushがsingleton (3-d,3-d) をblock1にTIGHTにmergeして X=((-1-b,-1-b),(-d,2-d),(5,4m-1),(4m+1,4m+1)) に到達（最後のinc 8m+2d-4・K2338のE1b Xと同型のregime exit・d=1ケースはちょうどL8 margin -1）。Gが妥当なブロック状態なのは m>=b+3d+9 のときかつそのときに限り（E2: block2長恒等式 m-b-3d-9）かつくさび b>=d+1 のときかつそのときに限り（W2: block0/block1 gap b+1-d>=2 がm非依存——censusくさびは構造的定理。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結・7/7）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, window-classification, singleton-structure, fully-factored-cap-algebra, conditional-merge-link, double-loop-relative-link]
aliases: [b4t7-7ray-template-universal, 7-ray-template-proof, l3-b4t7-1515z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が特定した第7位テンプレート（7 ray・可変count (b,c,d,f)・hull座標でcensus格子関係 c=d=f）の全称証明。step 3の閉形式inc=(2b+6d+8)m-6bd-6b-6d^2-30d-24とstep 5のdomain law m0=9+b+3d が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-b-3d-9 の構造的帰結（7/7 ray・singleton 0）。これにより226 clean ray中158 ray・83本中60本のimmortal rayが証明済みに（残り38テンプレート）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(6-b-3d)m+3(d+1)(b+d+4)] から death_m=floor(3(d+1)(b+d+4)/(b+3d-6))+1）。K2331 step 2の146/146観測のこのテンプレート分（5 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334〜K2339テンプレートと同じ。DomW（くさび）・DomWD（くさび+d_minus_s）はpublished Domのサブクラス（published blobは無変更）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く7つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成+inc望遠鏡+norm恒等式+cap代数）。cap差はK2334と同じ完全分解型（切片が線形因数に分解）——K2337/K2339の完全非分解型・K2338のSEMI-FACTORED型を経てのパターン回帰。"
  - type: related
    target: K2338
    note: "直前の文法拡張関係: 本項の文法はK2338（B4T12・12 ray）の文法に第2(2,2),(2,3)^dループを追加したもの。L1-L7はK2338と同じ状態鎖（本キットでself-containedに再証明）。d_minus_sリンクはK2338での初使用（1ループ）から本項の2ループ守備に拡張。E1bのregime exit状態XはK2338のXと同型（最後のinc 8m+2d-4 vs K2338の8m+2d-2）。K2338の4オフ格子singletonに対し本項はoff-lattice 0。"
  - type: related
    target: K2339
    note: "直前のテンプレート全称証明（9 ray）と同じperfect match grade（publishedグループとcensus可視集合が完全一致・singleton 0・off-lattice 0）。リンク使用の対照: K2339はr_minus_sの3回使用（3つの(1,2)^bループ・t依存per-step incを持つ(2,2)^fループ）、本項はd_minus_sの2ループ使用（両(2,3)ループ・per-step incは全ループt非依存）。K2339のm0-2はx==y停滞、本項のm0-2はNO stallのregime exit。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き2b+6d+8で2本（(2,1)傾き18・(3,1)傾き20）を担当し、この2本の不滅性が観測から全称証明へ昇格。累計60/83。残り23本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214/scripts/l3_b4t7.py
    role: verifier
    note: "証明スクリプト（B4T7PROOF_OK checks=5,139、2回実行byte-identical、<1秒）。L1-L10段階補題（4変数MP環(m,r,d,s)=(m,b,d,t)・corner oracle・L1-L7はK2338と同じ状態鎖の再証明・第2(2,3)ループはd_minus_sリンクの2回使用・両最終mergeはTIGHT隣接恒等式）・W1/W2くさび補題・E1/E1b/E2 edge補題（E1はblock3消滅3ブロック状態・L9 margin t=d-2がTIGHT・E1bは2ケース収束Y→regime exit X・NO stall）・D1-D4恒等式・D3 cap代数（完全分解切片+2ペア不滅oracle証明+一行全称代数）・D3b window分類整数代数（Gのb/d減少性+b>=7角落点kill+くさび角落点d>=3 kill+d∈{1,2}厳密表・1点window全称的非存在・全称）・windowedペア死亡点sweep（m0<=110全1,223ペア・うち1,218空window）・R1 replay 2,244点+R1b edge/exit 66+66点・R2 census biconditional 41,025点（可視265状態・可視ペアちょうど7・D3bと一致・0不一致）・R3 published b4-logとの7グループtie-in（全ray・c=d=f・mlo==m0 7/7・inc==閉形式・mhi==予言・連続性・可視集合完全一致）・R4 off-lattice probe 78文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214/output/b4t7_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ15件・R1/R2/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214/output/l3_b4t7_stdout.txt
    role: output
    note: "stdoutログ（notes 22件・checks 5,139・B4T7PROOF_OK終端行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214/README.md
    role: document
    note: "主張・d_minus_s 2ループ守備と完全分解cap回帰の説明・edge構造・証明構成・合成マージン表・有限tie-in開示・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-universal-1515z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 5本（0930z scripts 4本・1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの第7位族（7 ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を d 回、(2,2)、(2,3) を d 回、(2,2)、(2,3) を d 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義はcensus hull座標 (b,c,d,f)（(1,2)ループcount c・2つの(2,3)ループcount d,f）についての格子関係 c=d=f（K2335のc==b・K2337のc=d=b・K2338のc=fと同じ認識論的位置づけ・off-latticeはR4有限probeで開示）。定義域はくさび b>=d+1>=2（W2により構造的定理）。本項はK2338（B4T12）の文法の直接拡張（第2(2,2),(2,3)^dループの追加）であり、テンプレート系列で初めてループ相対no-mergeリンク（d_minus_s）が同一文法の2つのループを守備する。

## 新構造

- **d_minus_sリンクの2回使用（系列初の2ループ守備）**: 第1(2,3)ループ（L6）の徘徊singleton (1-t,1-t) がblock1 (-d,-d) にmergeするのは t>=d-1 のみ、第2(2,3)ループ（L9）の徘徊singleton (2-t,2-t) がblock1 (-d,1-d) にmergeするのは t>=d-1 のみ。両ループとも d>=t+2 で除外され、最終merge（L7・L10）は隣接恒等式（1-d=-d+1・2-d=(1-d)+1）でTIGHT。K2338の1ループ使用・K2339のr_minus_s 3回使用（3つの同型ループ）と対照的に、同一リンクが2つの異なる状態鎖（Q(t)系とP(t)系）を守備する。
- **cap代数の完全分解回帰**: 20m-inc=2[(6-b-3d)m+3(d+1)(b+d+4)]。切片が線形因数に分解する完全分解型はK2334/K2335/K2336以来で、K2337/K2339の完全非分解型・K2338のSEMI-FACTORED型の後のパターン回帰。テンプレートの構造複雑度（2ループ+merge2回）とcap代数の因数分解可能性は独立であることが系列で確定しつつある。
- **per-step incの全ループt非依存**: K2339の(2,2)^fループはt依存per-step inc（2m-8b-4t-20）を持ったが、本項の2つの(2,3)ループはともにt非依存（2m-2b-2d-8・2m-2b-4d-12）。ループ変数依存incは(2,2)型ループに特有の可能性が残る。

## 先行結果との関係

- K2331 step 3の閉形式とstep 5のdomain law（m0=9+b+3d）がこのテンプレートで全称昇格した。
- K2331 step 5のcensus端法則（mlo==m0）のこのテンプレート分がE2（block2長恒等式 m-b-3d-9）で構造化された（7/7）。
- K2333のimmortality conjectureはこのテンプレート（2/83本）で証明された。K2334〜K2339と合わせ60/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分5本が全称証明に含まれた。
- published b4-logのテンプレート7正準グループは全てrayで、census可視集合（R2・可視ペアちょうど7）と完全一致。1点windowは全称的に存在しない（最近傍(4,2): G=14=3.5*D）。

## 対象範囲

すべてのくさび b>=d+1>=2, m>=b+3d+9（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<m0 では G は妥当な状態ではなく（E2: block2長 m-b-3d-9）、m=m0-1 では文法は完走するがblock3消滅の3ブロック退化状態に到達し（E1・最後のinc 2d+4・L9 margin t=d-2 がちょうど0でTIGHT）、m=m0-2 では停滞せず2ケースがYに収束し最終pushでregime exit状態Xに到達する（E1b・最後のinc 8m+2d-4・K2338のXと同型）。off-wedge（d>=b）ではblock0/block1 gap b+1-d<=1 がm非依存にGを不妥当化（W2）。off-lattice文法 NOT(c=d=f) は範囲外（R4有限開示: 78文法中12停滞・66族外完走・0がG到達——(1,2) mergeはcに依らずt=b-1で発火し、(2,3) mergeはd=c・f=dを要求する）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L10 はすべて4変数MP環（m,b,d,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334-K2339テンプレート）。状態鎖 W→B(t)→E(t)→Q(t)→F→P(t)→G。L1-L7はK2338と同じ状態鎖（self-containedに再証明）、L8-L10は新状態（5ブロックP(t)族）。第2(2,3)ループはd_minus_sリンク（d>=t+2・DomWD）で解決（系列初の2ループ守備）、最終merge L10はt=d-1でdomain m>=b+3d+9=m0（TIGHT・margin 0）。L9の定義域 m>=b+2d+t+10 は出力ブロック3の非空性から導かれ、最悪角落点 t=d-2 が m0-1（E1でちょうどTIGHTに使用）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(6-b-3d)m+3(d+1)(b+d+4)] が多項式恒等式（切片は完全分解）。b+3d<=6の2ペア(2,1),(3,1)は傾き2(6-b-3d)>=0・切片6(d+1)(b+d+4)>0（正モノミアル代数）の一行全称代数で不滅（ペア毎oracle証明も併用）。b+3d>=7の死亡点は恒等式の整数論として厳密（death_m=floor(Q/D)+1・m0<=110の全1,223 windowedペアで検証・うち1,218は空window）。
4. D3b window分類（全称）: G=Q-m0*D=-b^2-3bd-6d^2+6d+66。window=[m0,m0+floor(G/D)]・非空⟺G>=0・1点⟺0<=G<D。Gはbについて（-2b-3d-1<0）・dについて（-3b-12d<0）厳密減少、G(7,d)=-6d^2-15d+17<0がb>=7を全滅、くさび角落点G(d+1,d)=-10d^2+d+65<0がd>=3を全滅、d∈{1,2}の厳密表からwindowedペアちょうど5本・1点windowの全称的非存在。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 2,244点（(b,d)くさび b∈[2,12], d∈[1,min(b-1,11)], m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 66点（m0-1で3ブロック状態到達・最後のinc 2d+4）+exit 66点（m0-2でregime exit状態X到達・最後のinc 8m+2d-4・NO stall）、R2 公開q20_extract.bfsによるcensus biconditional 41,025点（m0<=110の全くさび(b,d)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視265状態・可視ペアちょうど7（D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（7正準グループ・全ray・c=d=f 7/7・mlo==m0 7/7・inc==閉形式・mhi==予言（immortal 110/windowed death-1）・連続性・可視(b,d)集合と完全一致）、R4 off-lattice probe 78文法（(b,c,d,f)∈[1,3]^4・NOT(c=d=f and b>=d+1)・12停滞・66族外完走・0がG到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟺ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334-K2339 R2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り23本（他38テンプレート相当）・3 quasi ray・26 singletonのうち22本は未証明。immortality conjecture全体はopen。
- off-lattice文法 NOT(c=d=f) は本項の範囲外（有限実験で開示済み）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
