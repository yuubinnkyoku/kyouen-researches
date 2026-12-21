---
id: K2341
title: "定理（6-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e の全称記号証明・K2331分解3 quasi ray中第1本(2,1)の完全定理化）: 任意のくさび b>=e+1>=2（census格子関係 c=b を族の定義として採用・K2335 precedent）, m>=m0=2b+e+7（K2331 step 5のdomain law 7+2b+eと一致）で文法 T(b,e) が W(m) 上で完走（skipなし）し G(b,e,m)=((-1-b,-b),(1-e,1-e),(3,m-4-2b-e),(m-2-2b-e,4m)) に厳密到達すること。総incは (4b+2e+6)m-2(b+2)(b+2e+3)（ステップinc: seed 2m・各(0,1) push 2m・第1(1,1) push 2m-2b-4・各第1(1,2) push b回 2m-2b-4・第2(1,1) pushと各第2(1,2) push e回 2m-4b-8——全ループでper-step incがt非依存・全ステップinc>=4）。cap差が完全分解形 20m-inc=2[(7-2b-e)m+(b+2)(b+2e+3)]（切片が線形因数 (b+2)(b+2e+3) に分解——K2340に続き2回連続の完全分解型回帰。死亡法則は切片 Q=(b+2)(b+2e+3) を使用）。帰結: 2b+e<=7 はちょうど2ペア (2,1),(3,1) のみで全 m>=m0 で可視（不滅——傾き 2(7-2b-e)>=0・切片 2(b+2)(b+2e+3)>0（b^2+2be+5b+4e+6 の全モノミアルがb>=2,e>=1で正）の一行全称代数+ペア毎oracle。K2333の83本のimmortal rayのうち2本が証明済みに昇格し、K2334の28本・K2335の9本・K2336の12本・K2337の3本・K2338の5本・K2339の1本・K2340の2本と合わせ累計62/83）、2b+e>=8 は m<=Q/(2b+e-7) まで可視で death_m=floor(Q/(2b+e-7))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・m0<=110の全848 windowedペアで死亡点厳密検証済み・うち844は空window）。window分類（D3b全称整数代数）: Gfun(b,e)=Q-m0(2b+e-7)=-3b^2-2be-e^2+5b+4e+55 とおくと window=[m0,m0+floor(Gfun/(2b+e-7))]・非空⟺Gfun>=0・1点window⟺0<=Gfun<2b+e-7。Gfunはbについて（増分-6b-2e+2<0）・くさび上eについて（増分-2b-2e+3<0）厳密減少で、Gfun(5,1)=-2<0 が b>=5 を全滅させ、b∈{2,3,4}の厳密表から windowedペアはちょうど4本（(3,2) 長さ36・(4,1) 長さ12・(4,2) 長さ6・(4,3) 長さ2——(4,3)の2点windowは系列最短）で、1点windowは全称的に存在しない（最近傍 (4,3) は Gfun=6=1.5*D）。よってテンプレートのオン格子 m<=110 census足跡は6グループ（2 immortal ray+4 windowed ray+1 quasi ray）に完全確定し、published b4-logのテンプレート6グループと厳密一致。HEADLINE（新構造・系列初）: 3 quasi rayのうち第1本 (2,1) グループが完全に定理化された——(a) anomalous prefix（m=10=m0-2）はちょうどE1b regime-exit状態 X(2,1,10)=((-3,-2),(0,0),(4,39),(41,41)) でinc 180（E1c2恒等式: X-total == INC+6m+4b+2e+6——m0-2では退化pushのincがregime公式と恒等的に一致し最終pushのみ逸脱 inc 8m+2e-2）、published b4-log.jsonのanomalous_prefixレコードと状態・incがbyte-equal（replay検証済み）。(b) prefixが(2,1)のみであることも全称証明: f(b,e)=cap(m0-2)-X-inc=-6b^2-4be-2e^2+2b+4e+46 はbについて（増分-12b-4e-4<0）・eについて（増分-4b-4e+2<0）厳密減少、f(2,1)=20>=0・f(3,1)=-12<0 → X prefixのcensus可視は(2,1)のみ（D3b(vii)・R2bで66中1ペアと確認）。(c) hole（m=11=m0-1）はちょうどE1 3-block edge（最終(1,2) pushがblock1・block2を同時消滅させ4ブロック宇宙の外）で、最後のinc 2e+4 == 2m-4b-8 at m0-1 が恒等式（E1c）のため総incはray法則上（(2,1): 120=16*11-56——hole状態はinc-on-law）。(d) ray本体は[m0,110]（n_ray=99=110-m0+1）、census端法則 mlo(ray)==m0 は6/6で構造的。新技法: (1) 両(1,2)ループが同一r_minus_sリンク（b>=t+2・published Dom plan）で守備されるのは系列初（K2339の同一リンク3回使用は3つの同型ループ・K2340のd_minus_s 2ループ守備は2つの異なるリンク種——本項は同一リンクが2つの異なる状態鎖を守備）。L4a角落点t=b-2はリンクtight（L4b merge）、L6角落点t=e-2はくさびマージン b-e-1>=0。(2) くさびは二重に構造的（W2+D4b）: L7 mergeがちょうどe=bで発火し、L6ループ範囲t<=e-2がリンク内に収まる。(3) 両merge（L4b・L5隣接）はTIGHT恒等式（-b=(-1-b)+1）。(4) m=m0-1=b+3d+8対応の2b+e+6ではblock1・block2同時消滅の3ブロック状態 ((-1-b,-b),(1-e,1-e),(4,4m)) に完走（E1・最後のinc 2e+4・E1c恒等式でinc-on-law）、m=m0-2=2b+e+5では停滞せず（E1b・K2336/K2338/K2340型・K2337/K2339のx==y停滞と対照）2ケース（e=1: 第2(1,1) pushがblock1 [2,3] を空化・e>=2: t=e-2 pushがblock2 singleton (3,3) を空化）が Y=((-1-b,-b),(2-e,2-e),(4,4m)) に収束し、最終push inc 8m+2e-2 でregime exit X=((-1-b,-b),(1-e,1-e),(4,4m-1),(4m+1,4m+1)) に到達（K2338/K2340のE1b Xと同型・e=1ケースはちょうどL5 margin -1）。Gが妥当なブロック状態なのは m>=2b+e+7 のときかつそのときに限り（E2: block2長恒等式 m-2b-e-7）かつくさび b>=e+1 のときかつそのときに限り（W2: block0/block1 gap b+1-e>=2 がm非依存——censusくさびは構造的定理。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結・6/6）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, window-classification, quasi-ray-structure, fully-factored-cap-algebra, conditional-merge-link, identical-link-pair, anomalous-prefix-theorem]
aliases: [b4t6-6ray-template-universal, 6-ray-template-proof, quasi-ray-first-theoremized, l3-b4t6-1550z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が特定した第8位テンプレート（6グループ・5 clean ray+1 quasi ray・可変count (b,c,f)・hull座標でcensus格子関係 c=b）の全称証明。step 3の閉形式inc=(4b+2e+6)m-2(b+2)(b+2e+3)とstep 5のdomain law m0=7+2b+e が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-2b-e-7 の構造的帰結（6/6グループ）。これにより226 clean ray中163 ray・83本中62本のimmortal ray・3 quasi ray中1本が証明済みに（残り37テンプレート）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(7-2b-e)m+(b+2)(b+2e+3)] から death_m=floor((b+2)(b+2e+3)/(2b+e-7))+1）。K2331 step 2の146/146観測のこのテンプレート分（4 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334〜K2340テンプレートと同じ。DomW（くさび）はpublished Domのサブクラス（published blobは無変更）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く8つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成+inc望遠鏡+norm恒等式+cap代数）。cap差はK2340に続き2回連続の完全分解型（切片が線形因数に分解）——K2337/K2339の完全非分解型・K2338のSEMI-FACTORED型を経た後のパターン定着。"
  - type: related
    target: K2340
    note: "直前のテンプレート全称証明（7 ray）との対照: K2340はd_minus_sリンクが2つの(2,3)ループを守備（2つの異なるリンク種が各1ループ）、本項は同一r_minus_sリンクが2つの(1,2)ループ（異なる状態鎖 E(t)系とN(t)系）を守備——同一リンク対は系列初。E1bのregime exit状態XはK2338/K2340のXと同型（最後のinc 8m+2e-2 vs K2340の8m+2d-4）。K2340のm0-2もNO stall regime exit。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き4b+2e+6で2本（(2,1)傾き16・(3,1)傾き20）を担当し、この2本の不滅性が観測から全称証明へ昇格。累計62/83。残り21本は未証明（immortality conjectureは引き続き部分解決）。"
  - type: related
    target: K2335
    note: "census格子関係 c=b を族の定義として採用した precedent（K2335のc==bと同じ認識論的位置づけ）。off-latticeはR4有限probeで開示（24文法中15停滞・9族外完走・0がG到達）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214/scripts/l3_b4t6.py
    role: verifier
    note: "証明スクリプト（B4T6PROOF_OK checks=3,668、2回実行byte-identical、<1秒）。L1-L7段階補題（4変数MP環(m,r,d,s)=(m,b,e,t)・corner oracle・両(1,2)ループは同一r_minus_sリンクで守備——系列初の同一リンク対・両mergeはTIGHT隣接恒等式）・W1/W2くさび補題（二重に構造的）・E1/E1c/E1b/E1c2/E2 edge補題（E1はblock1・block2同時消滅3ブロック状態・E1c恒等式でhole状態はinc-on-law・E1bは2ケース収束Y→regime exit X・NO stall・E1c2恒等式でX-total==INC+6m+4b+2e+6）・D1-D4恒等式・D3 cap代数（完全分解切片+2ペア不滅oracle証明+一行全称代数）・D3b window分類整数代数（Gfunのb/e減少性+Gfun(5,1)角落点kill+b∈{2,3,4}厳密表・1点window全称的非存在・(vii) anomalous-prefix可視性関数fの単調性とf(2,1)/f(3,1)切断——prefixは(2,1)のみ・全称）・windowedペア死亡点sweep（m0<=110全848ペア・うち844空window）・R1 replay 2,244点+R1b edge/exit 66+66点・R2 census biconditional 29,036点（可視252状態・可視ペアちょうど6・D3bと一致・0不一致）・R2b edge census biconditional（X prefix可視は66中1ペア(2,1)のみ・E1 hole状態は7ペア可視でinc-on-law）・R3 published b4-logとの6グループtie-in（5 ray+1 quasi・anomalous prefixはE1b Xとbyte-equal・holeはE1 edge・n_ray=99=110-m0+1・0 off-lattice）・R4 off-lattice probe 24文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214/output/b4t6_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ15件・R1/R2/R2b/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214/output/l3_b4t6_stdout.txt
    role: output
    note: "stdoutログ（notes 26件・checks 3,668・B4T6PROOF_OK終端行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214/README.md
    role: document
    note: "主張・quasi ray (2,1)完全定理化（HEADLINE）の説明・同一r_minus_sリンク対と完全分解cap 2回連続・edge構造（E1/E1c/E1b/E1c2）・証明構成・合成マージン表・有限tie-in開示・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-universal-1550z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 5本（0930z scripts 4本・1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean ray+3 quasi ray+26 singletonを45族テンプレートに集約したうちの第8位族（6グループ・5 clean ray+1 quasi ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を b 回、(1,1)、(1,2) を e 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義はcensus hull座標 (b,c,f)（第1(1,2)ループcount c・第2(1,2)ループcount f）についての格子関係 c=b（K2335のc==bと同じ認識論的位置づけ・off-latticeはR4有限probeで開示）。定義域はくさび b>=e+1>=2（W2+D4bにより二重に構造的定理）。本項の中心的な新規性は、K2331分解の3 quasi rayのうち第1本 (2,1) グループが初めて汎用単一段階補題に帰着したことである: anomalous prefix・そのinc・hole・ray本体の開始点・prefixの一意性がすべて機械検証済み構造になった。

## 新構造

- **第1 quasi ray (2,1) の完全定理化（系列初）**: anomalous prefix（m0-2）はE1b regime-exit状態Xとbyte-equal（incはE1c2恒等式で精確予言・(2,1)で180）、hole（m0-1）はE1 3-block edgeでE1c恒等式によりinc-on-law（(2,1)で120=16*11-56）、ray本体は[m0,110]（端法則 mlo==m0 が構造的）、そしてprefixの一意性がf単調性定理（D3b(vii)）で全称証明された。quasi rayが「異常な接頭辞を持つray」としてではなく、3つのedge補題（E1/E1c/E1b/E1c2）の帰結として完全に説明された。
- **同一r_minus_sリンク対（系列初）**: 2つの(1,2)ループ（L4a・L6）が同一のループ相対no-mergeリンク b>=t+2（published Dom plan・新しいリンク種を導入せず）で守備される。K2339の同一リンク3回使用は3つの同型ループ、K2340の2ループ守備はd_minus_sという新リンク種だったのに対し、本項は同一リンクが2つの異なる状態鎖を守備する。L4a角落点t=b-2はリンクtight（L4b mergeそのもの）、L6角落点t=e-2はくさびマージンb-e-1>=0。
- **くさびの二重構造性（W2+D4b）**: くさび b>=e+1 は(1) Gの妥当性（gap b+1-e>=2・m非依存）、(2) L7 no-merge点（mergeはちょうどe=bで発火）、(3) L6ループ範囲のリンク内収容、の3役を担う。
- **cap代数の完全分解2回連続**: 20m-inc=2[(7-2b-e)m+(b+2)(b+2e+3)]。K2340に続き2回連続で切片が線形因数に分解。テンプレートの構造複雑度とcap代数の因数分解可能性の独立性がさらに強化された。

## 先行結果との関係

- K2331 step 3の閉形式とstep 5のdomain law（m0=7+2b+e）がこのテンプレートで全称昇格した。
- K2331 step 5のcensus端法則（mlo==m0）のこのテンプレート分がE2（block2長恒等式 m-2b-e-7）で構造化された（6/6・quasiグループのray本体にも拡張）。
- K2333のimmortality conjectureはこのテンプレート（2/83本）で証明された。K2334〜K2340と合わせ62/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分4本が全称証明に含まれた。
- published b4-logのテンプレート6正準グループ（5 ray+1 quasi）はcensus可視集合（R2・可視ペアちょうど6）と完全一致。1点windowは全称的に存在しない（最近傍(4,3): Gfun=6=1.5*D・2点windowは系列最短）。

## 対象範囲

すべてのくさび b>=e+1>=2, m>=2b+e+7（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<m0 では G は妥当な状態ではなく（E2: block2長 m-2b-e-7）、m=m0-1 では文法は完走するがblock1・block2同時消滅の3ブロック退化状態に到達し（E1・最後のinc 2e+4・E1c恒等式でhole状態はinc-on-law）、m=m0-2 では停滞せず2ケースがYに収束し最終pushでregime exit状態Xに到達する（E1b・最後のinc 8m+2e-2・K2338/K2340のXと同型）。off-wedge（e>=b）ではblock0/block1 gap b+1-e<=1 がm非依存にGを不妥当化（W2）。off-lattice文法 NOT(c=b and 1<=f<=b-1) は範囲外（R4有限開示: 24文法中15停滞・9族外完走・0がG到達——c>bは(1,2)ループmergeをt=b-1で途中発火させ、c<bは第1(1,2)ループをmerge点の前に停止させ、f>=bはL7 mergeをe=bで発火させる）。残り2 quasi ray（(0,1),(1,2) 系・(0,0),(0,1),(1,2),(1,3) 系のprefix構造）は本キットの範囲外。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L7 はすべて4変数MP環（m,b,e,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334-K2340テンプレート）。状態鎖 W→B(t)→E(t)→M1→N(t)→G。両(1,2)ループは同一published Dom r_minus_sリンク（b>=t+2）で解決（系列初の同一リンク対）、両merge（L4b・L5隣接）はTIGHT恒等式、L7 no-mergeはちょうどくさび。L7の定義域 m>=2b+e+7=m0（TIGHT・margin 0）。L6の最悪角落点 t=e-2 は m0-1（E1でちょうどTIGHTに使用）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(7-2b-e)m+(b+2)(b+2e+3)] が多項式恒等式（切片は完全分解・2回連続）。2b+e<=7の2ペア(2,1),(3,1)は傾き2(7-2b-e)>=0・切片2(b+2)(b+2e+3)>0（正モノミアル代数）の一行全称代数で不滅（ペア毎oracle証明も併用）。2b+e>=8の死亡点は恒等式の整数論として厳密（death_m=floor(Q/D)+1・m0<=110の全848 windowedペアで検証・うち844は空window）。
4. D3b window分類（全称）: Gfun=Q-m0*D=-3b^2-2be-e^2+5b+4e+55。window=[m0,m0+floor(Gfun/D)]・非空⟺Gfun>=0・1点⟺0<=Gfun<D。Gfunはbについて（-6b-2e+2<0）・くさび上eについて（-2b-2e+3<0）厳密減少、Gfun(5,1)=-2<0がb>=5を全滅、b∈{2,3,4}の厳密表からwindowedペアちょうど4本・1点windowの全称的非存在、および(vii) anomalous-prefix可視性関数 f=cap(m0-2)-X-inc=-6b^2-4be-2e^2+2b+4e+46 のb/e厳密減少性（増分-12b-4e-4<0・-4b-4e+2<0）と f(2,1)=20>=0・f(3,1)=-12<0 によるprefixの(2,1)一意性。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 2,244点（(b,e)くさび b∈[2,12], e∈[1,min(b-1,11)], m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 66点（m0-1で3ブロック状態到達・最後のinc 2e+4・総incはray法則上）+exit 66点（m0-2でregime exit状態X到達・最後のinc 8m+2e-2・総inc==INC+6m+4b+2e+6・NO stall）、R2 公開q20_extract.bfsによるcensus biconditional 29,036点（m0<=110の全くさび(b,e)・m∈[1,110]・所属⟺inc<=20m・BFS inc==閉形式・可視252状態・可視ペアちょうど6（D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R2b edge census biconditional（X状態は66中1ペア(2,1)のみ可視・D3b(vii)と一致・E1 hole状態は7ペア可視でinc-on-law）、R3 published b4-log.jsonとのtie-in（6正準グループ・5 rayはmlo==m0 5/5・inc==閉形式・mhi==予言（immortal 110/windowed death-1）・連続性・quasi (2,1)はmlo==m0-2・holes==[m0-1]・n_ray==99==110-m0+1・anomalous_prefixはE1b X(2,1,10)と状態・inc byte-equal（replay検証）・0 off-lattice・可視(b,e)集合と完全一致）、R4 off-lattice probe 24文法（(b,c,f)∈[1,3]^3・NOT(c=b and 1<=f<=b-1)・15停滞・9族外完走・0がG到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟺ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334-K2340 R2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り21本（他37テンプレート相当）・残り2 quasi ray・26 singletonは未証明。immortality conjecture全体はopen。
- off-lattice文法 NOT(c=b and 1<=f<=b-1) は本項の範囲外（有限実験で開示済み）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
