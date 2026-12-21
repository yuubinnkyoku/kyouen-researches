---
id: K2339
title: "定理（9-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^f の全称記号証明・deg2-loo異常の解決）: 任意の b,f>=1（census格子関係 c1=c2=c3=b を族の定義として採用・K2335/K2337 precedent）, m>=m0=4b+2f+11（K2331 step 5のdomain law 11+4b+2eと一致）で文法 T(b,f) が W(m) 上で完走（skipなし）し F(b,f,m)=((-1-b,2-b),(3,f+3),(f+5,m-4b-6-f),(m-4b-4-f,4m)) に厳密到達すること。総incは (10+8b+2f)m-12b^2-8bf-44b-2f^2-18f-40（ステップinc: seed 2m・各(0,1) push 2m・第1(1,1) push 2m-2b-4・loop1各(1,2) push 2m-2b-4（b回・merge込み）・第2(1,1) push 2m-4b-8・loop2各 2m-4b-8・第3(1,1) push 2m-6b-12・loop3各 2m-6b-12・第4(1,1) push 2m-8b-16・t番目(2,2) push 2m-8b-4t-20——テンプレート系列で初のループ変数依存のper-step inc・全ステップinc>=4）。cap差がこのテンプレートでは完全非分解形 20m-inc=2[(5-4b-f)m+Q]、Q=6b^2+4bf+f^2+22b+9f+20 は有理数上分解不能（f方向判別式 -8b^2-16b+1<0（負の首項係数でQ(b)上非平方）・b方向判別式 -8f^2-40f+4<0・傾き因数 4b+f-5 はQを割らない（f=5-4bでのQの値は 6b^2-34b+90 で非零・b=1で62）——K2337に続く2つ目の完全非分解型cap）。帰結: 4b+f<=5 はちょうど1ペア (1,1) のみで全 m>=m0 で可視（不滅——系列初の単一immortalテンプレート。傾き 2(5-4b-f)>=0・切片 2Q>0（Qの全モノミアルがb,f>=1で正）の一行全称代数+ペア毎oracle。K2333の83本のimmortal rayのうち1本が証明済みに昇格し、K2334の28本・K2335の9本・K2336の12本・K2337の3本・K2338の5本と合わせ累計58/83）、4b+f>=6 は m<=Q/(4b+f-5) まで可視で death_m=floor(Q/(4b+f-5))+1（K2330 R5死亡法則のこのテンプレートでの全称証明・m0<=110の全575 windowedペアで死亡点厳密検証済み・うち567は空window）。window分類（D3b全称整数代数）: G(b,f)=Q-m0(4b+f-5)=-10b^2-8bf-f^2-2b+8f+75 とおくと window=[m0,m0+floor(G/(4b+f-5))]・非空⟺G>=0・1点window⟺0<=G<4b+f-5。Gはbについて厳密減少（増分 -20b-8f-12<0）で、G(3,f)=-f^2-16f-21<0 が b>=3 を全滅させ、b∈{1,2}の厳密表から windowedペアはちょうど8本（b=1: f∈[2,7] 長さ60/28/16/10/6/3・b=2: f∈{1,2} 長さ6/3・全m0<=110）で、1点windowは全称的に存在しない（最近傍 (1,7) は G=14 vs D=6・(2,2) は G=11 vs D=5）。よってテンプレートのオン格子 m<=110 census足跡は9 ray（1 immortal+8 windowed）・singleton 0に完全確定し、published b4-logのテンプレート9グループは全てray（kinds 9 ray・0 singleton）でcensus可視集合と厳密一致。中心的新事実——deg2-loo異常の解決: K2331 step 3がcascadeに抵抗したとして特定した本テンプレート（9メンバー・leave-one-outで解決し1メンバー（可変count全て1）をmerge退化異常として除去）の異常状態は、全称証明がschemaを導出したことで解決する——真の F(b,f,m) 式は(1,1)を含む9メンバー全員を被覆する。(1,1)の「merge退化」性は b=1 で各(1,2)^bループの非merge区間 t=0..b-2 が空になりmerge補題L4b/L6b/L8bがt=0で発火する純mergeコーナーにすぎず、同じ補題で一様に処理される。looのrank不足はメンバーのhull座標のfitting artifact（9点中7点がb=1上で共線）であり、state-schema異常ではない。published b4fam3のendpoint証明書行はuniversal式と厳密一致し、inc intercept証明書はkept members上で有効な非一意証明書（universal式はfitには見えなかった-12b^2項を追加）。新技法: (1) 同一Dom r_minus_sリンク（b>=t+2）の3回使用（3つの(1,2)^b条件付きmergeループを各々「非mergeループ(L4a/L6a/L8a)+最終merge(L4b/L6b/L8b)」で解決——K2337の2回使用を更新する3回使用）。(2) (2,2)^fループは両mergeが隣接恒等式（singleton t+4 のblock1 (3,3+t)へのmerge・singleton m-4b-5-t のblock3へのmerge）でリンク不要だが、per-step incがt依存（2m-8b-4t-20）で、最悪角落点 t=f-1 がちょうど m0（TIGHT）。(3) m=m0-1=4b+2f+10 ではblock2消滅の3ブロック状態 ((-1-b,2-b),(3,f+3),(f+6,4m)) に完走（E1・最後のinc 4・Fには非到達）、m=m0-2=4b+2f+9 では最終(2,2)以外完走（L10 margin t=f-2 がちょうど0でtight・L9 margin 2f-2 はf=1でtight）し最終pushはx==y==f+4で停滞（E1b・K2335/K2337型停滞の構造化）。Fが妥当なブロック状態なのは m>=4b+2f+11 のときかつそのときに限る（E2: block2長恒等式 m-4b-2f-11。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結・9/9）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, window-classification, singleton-structure, irreducible-cap-algebra, deg2-loo-anomaly-resolution, conditional-merge-link, t-dependent-step-inc]
aliases: [b4t9-template-universal, 9-ray-template-proof, deg2-loo-anomaly-resolved, l3-b4t9-1445z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 3がcascadeに抵抗するdeg2-loo異常テンプレートとして特定した (0,0),(0,1),(1,1),(1,2),(1,1),(1,2),(1,1),(1,2),(1,1),(2,2)（9 ray・可変count位置 (b,c1,c2,c3,f)・hull座標でcensus格子関係 c1=c2=c3=b）の全称証明。step 3のloo閉形式（8 kept members）とstep 5のdomain law m0=11+4b+2e が本項で記号証明された（fit→proof昇格）。step 3の異常メンバー(1,1)の除外が不要であったことが確定（universal F式が9メンバー全員を被覆・異常はfitting artifact）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-4b-2f-11 の構造的帰結（9/9 ray・singleton 0）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（20m-inc=2[(5-4b-f)m+Q] から death_m=floor(Q/(4b+f-5))+1）。K2331 step 2の146/146観測のこのテンプレート分（8 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334/K2335/K2336/K2337/K2338テンプレートと同じ。本項ではpublished Domをそのまま使用（くさび・サブクラス不要）。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く6つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成+inc望遠鏡+norm恒等式+cap代数）。相違点: K2334の2 singleton（death=m0+1型）に対し本項はsingleton 0（1点windowの全称的非存在・K2335/K2338と同数だが代数的証明）。"
  - type: related
    target: K2335
    note: "census格子関係を族の定義に採用したprecedent（c==b）。本項はc1=c2=c3=bで同じ位置づけ（9 census ray全てon-lattice・off-latticeはR4有限開示: 234文法・213停滞・21族外完走・0がF到達）。1点windowの全称的非存在はK2335/K2338と同様。"
  - type: related
    target: K2336
    note: "くさび形定義域を持つテンプレート（18 ray）との対照: 本項はくさび不要（b,f>=1の全格子）でpublished Domをそのまま使用。K2336のm0-2 regime exitに対し本項のm0-2はK2335/K2337型のx==y停滞。"
  - type: related
    target: K2337
    note: "直前の完全非分解型capテンプレート（15 ray）。本項は2つ目の完全非分解型（判別式2方向+傾き因数非除性の3条件証明）。同一r_minus_sリンクの使用回数がK2337の2回から本項の3回に更新。K2337の3 singleton（構造的オン格子）に対し本項はsingleton 0。m0-2は両者ともx==y停滞（本項はL10 margin t=f-2がちょうど0・L9 margin 2f-2がf=1でtightと構造化）。"
  - type: related
    target: K2338
    note: "直前のテンプレート全称証明（12 ray・SEMI-FACTORED型cap）。capパターンはK2337と本項の完全非分解型・K2338のSEMI-FACTORED型・K2334/35/36の完全分解型の4種に。K2338の4 singletonがオフ格子族外だったのに対し本項はオン格子9 ray・singleton 0でpublishedグループと完全一致。K2338のm0-2二ケース収束に対し本項のm0-2は停滞（K2335/K2337型）。累計で226 clean ray中151 ray・83本中58本のimmortal rayが証明済みに。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き10+8b+2fで1本（(1,1)傾き20——4b+f<=5の唯一ペア）を担当し、この1本の不滅性が観測から全称証明へ昇格。系列初の単一immortalテンプレート。残り25本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214/scripts/l3_b4t9.py
    role: verifier
    note: "証明スクリプト（B4T9PROOF_OK checks=2,603、2回実行byte-identical、約25秒）。L1-L10段階補題（4変数MP環(m,r,d,s)=(m,b,f,t)・corner oracle・3つの(1,2)^bループを同一r_minus_sリンクで解決（3回使用）・(2,2)^fループは両merge隣接恒等式+t依存per-step inc・最悪角落点t=f-1がちょうどm0でTIGHT）・E1/E1b/E2 edge補題（E1はblock2消滅3ブロック状態・E1bは最終(2,2)のx==y==f+4停滞）・D1-D4恒等式・D3 cap代数（完全非分解証明: 両判別式負+傾き因数非除性）+単一ペア(1,1)不滅oracle証明+一行全称代数・D3b window分類整数代数（Gのb減少性+G(3,f)<0によるb>=3全滅+b∈{1,2}厳密表・1点window全称的非存在・全称）・windowedペア死亡点sweep（m0<=110全575ペア・うち567空window）・R1 replay 1,666点+R1b edge 49点+stall 49点（m0-2の完了ステップ数4b+f+4も検証）・R2 census biconditional 19,000点（m0<=110の全(b,f)・可視226状態・可視ペアちょうど9・D3bと一致・0不一致）・R3 published b4-logとの9グループtie-in（kinds全ray・c1=c2=c3=b 9/9・mlo==m0 9/9・inc==閉形式・mhi==予言・連続性・異常メンバー(1,1)被覆でdeg2-loo異常解決を機械確認）・R4 off-lattice probe 234文法。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214/output/b4t9_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ16件・R1/R2/R3/R4統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214/output/l3_b4t9_stdout.txt
    role: output
    note: "stdoutログ（notes 22件・checks 2,603・B4T9PROOF_OK終端行）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214/README.md
    role: document
    note: "主張・deg2-loo異常解決の説明・triple r_minus_sリンクとt依存f-loop・edge構造・証明構成・有限tie-in開示・再生手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214/MANIFEST-sha256
    role: document
    note: "キット5ファイル+依存pin 5本（0930z scripts 4本・1145z b4-log.json）のsha256。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうち、step 3がcascadeに抵抗するdeg2-loo異常テンプレートとして特定した族（9 ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1)、(1,2) を b 回、(1,1)、(1,2) を b 回、(1,1)、(1,2) を b 回、(1,1)、(2,2) を f 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義はcensus hull座標 (b,c1,c2,c3,f)（3つの(1,2)ループのcount c1,c2,c3）についての格子関係 c1=c2=c3=b（K2335のc==b・K2337のc=d=b・K2338のc=fと同じ認識論的位置づけ・off-latticeはR4有限probeで開示）。定義域は全格子 b,f>=1（くさび不要・published Domをそのまま使用）。

## deg2-loo異常の解決（本項の中心的新事実）

- K2331 step 3はこのテンプレートの閉形式fitがcascadeに抵抗し、leave-one-out（1メンバー除去）で解決した: 除去されたメンバーは可変count全て1（(b,f)=(1,1)）で「merge退化異常」（block2 hi端点が通常のf+3でなく1）、残り8メンバーはdeg2厳密形式（rank不足だが整合な非一意証明書）と特定していた。
- 本項の全称証明はschemaを導出するため、この異常の位置づけが確定する: 真の F(b,f,m) 式は(1,1)を含む9メンバー全員を被覆する。R3がb4-logの9グループ全て（(1,1)含む）でstate・incの厳密一致を機械確認。
- (1,1)の「merge退化」性の正体: b=1では各(1,2)^bループの非merge区間 t=0..b-2 が空であり、merge補題L4b/L6b/L8bがt=0（最初のpush）で発火する純mergeコーナー。補題はb>=1で一様にこのケースを被覆（L4bのdomain m>=2b+5はb=1でm>=7）。
- looのrank不足はメンバーのhull座標のfitting artifact（9点中7点がb=1上で共線）であり、state-schema異常ではない。
- published b4fam3のendpoint証明書行はuniversal F式と厳密一致。inc intercept証明書はkept members上で有効な非一意証明書（universal式はfitには見えなかった-12b^2項を追加）。

## 先行結果との関係

- K2331 step 3のloo閉形式（8 kept members）とstep 5のdomain law（m0=11+4b+2e・eは(2,2) count=f）が本項で全称昇格した。
- K2331 step 5のcensus端法則（mlo==m0）のこのテンプレート分がE2（block2長恒等式 m-4b-2f-11）で構造化された（9/9）。
- K2333のimmortality conjectureはこのテンプレート（1/83本）で証明された。K2334・K2335・K2336・K2337・K2338と合わせ58/83。系列初の単一immortalテンプレート（4b+f<=5の解は(b,f)=(1,1)のみ）。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分8本が全称証明に含まれた。
- published b4-logのテンプレート9正準グループは全てray（kinds 9 ray・0 singleton）で、census可視集合（R2・可視ペアちょうど9）と完全一致。1点windowは全称的に存在しない（最近傍(1,7): G=14 vs D=6・(2,2): G=11 vs D=5）。

## 対象範囲

すべての b,f>=1, m>=4b+2f+11（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<m0 では F は妥当な状態ではなく（E2: block2長 m-4b-2f-11）、m=m0-1 では文法は完走するがblock2消滅の3ブロック退化状態に到達し（E1・最後のinc 4）、m=m0-2 では最終(2,2)以外完走し最終pushがx==y==f+4で停滞する（E1b・L10 margin t=f-2 がちょうど0・L9 margin 2f-2 はf=1でtight。K2335/K2337型停滞の構造化）。off-lattice文法 NOT(c1=c2=c3=b) は範囲外（R4有限開示: c>bはmergeをループ途中で発火させ、c<bはmerge前にループを停止させる）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L10 はすべて4変数MP環（m,b,f,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334-K2338テンプレート）。状態鎖 W→B(t)→E(t)→M1→N1(t)→M2→N2(t)→M3→Q(t)→F。3つの(1,2)^b条件付きmergeループは各々「非mergeループ(L4a/L6a/L8a: 0<=t<=b-2)+最終merge(L4b/L6b/L8b: t=b-1)」で同一Dom r_minus_sリンク b>=t+2 により解決（同一リンクの3回使用はK2337の2回を更新する初記録）。b=1では非merge区間が空でmergeが最初のpush（純mergeコーナー・補題は一様に被覆）。(2,2)^fループは両mergeが隣接恒等式（リンク不要）だがper-step incがt依存（2m-8b-4t-20・系列初）で、最悪角落点 t=f-1 のdomain m>=4b+2t+13 がちょうどm0=4b+2f+11（TIGHT・margin 0）。
2. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
3. cap代数 D3: 20m-inc=2[(5-4b-f)m+Q]（Q=6b^2+4bf+f^2+22b+9f+20）が多項式恒等式。Qは有理数上完全に分解不能（f方向判別式-8b^2-16b+1<0・b方向判別式-8f^2-40f+4<0・傾き因数4b+f-5はQを割らない: f=5-4bでQ=6b^2-34b+90≠0・b=1で62）——K2337に続く2つ目の完全非分解型cap。4b+f<=5の唯一ペア(1,1)は傾き2(5-4b-f)>=0・切片2Q>0（正モノミアル代数）の一行全称代数で不滅（ペア毎oracle証明も併用）。4b+f>=6の死亡点は恒等式の整数論として厳密（death_m=floor(Q/(4b+f-5))+1・m0<=110の全575 windowedペアで検証・うち567は空window）。
4. D3b window分類（全称）: G=Q-m0(4b+f-5)=-10b^2-8bf-f^2-2b+8f+75。window=[m0,m0+floor(G/(4b+f-5))]・非空⟺G>=0・1点⟺0<=G<4b+f-5。Gはbについて厳密減少（-20b-8f-12<0）、G(3,f)=-f^2-16f-21<0がb>=3を全滅、b∈{1,2}の厳密表からwindowedペアちょうど8本（b=1: f∈[2,7]長さ60/28/16/10/6/3・b=2: f∈{1,2}長さ6/3）・1点windowの全称的非存在。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 1,666点（(b,f)∈[1,7]^2, m∈[m0,m0+30]∪{200,500,1000}・完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 49点（m0-1で3ブロック状態到達・最後のinc 4）+stall 49点（m0-2で最終(2,2)のx==y==f+4停滞・完了ステップ数4b+f+4・全先行push完走）、R2 公開q20_extract.bfsによるcensus biconditional 19,000点（m0<=110の全(b,f)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視226状態・可視ペアちょうど9（D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（9正準グループ・kinds全ray・c1=c2=c3=b 9/9・mlo==m0 9/9・inc==閉形式・mhi==予言（immortal 110/windowed death-1）・連続性・可視(b,f)集合と完全一致・異常メンバー(1,1)被覆でdeg2-loo異常解決を機械確認）、R4 off-lattice probe 234文法（(b,c1,c2,c3,f)∈[1,3]^5・NOT(c1=c2=c3=b)・213停滞・21族外完走・0がF到達）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟺ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334-K2338 R2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り25本（他39テンプレート相当）・3 quasi ray・26 singletonのうち22本は未証明。immortality conjecture全体はopen。
- off-lattice文法 NOT(c1=c2=c3=b) は本項の範囲外（有限実験で開示済み）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
