---
id: K2336
title: "定理（18-rayテンプレート族 (0,0),(0,1)^b,(1,1),(1,2)^d の全称記号証明）: 任意の b>=2, 1<=d<=b-1（くさび形定義域）, m>=b+d+5 で文法 T(b,d) が W(m) 上で完走（skipなし）し F(b,d,m)=((-1-b,-1-b),(-d,-d),(2,m-3-b-d),(m-1-b-d,4m)) に厳密到達すること。総incは (2b+2d+4)m+(-2bd-4d-2b-4)（ステップinc: seed 2m・各(0,1) push 2m・(1,1) push 2m-2b-4・各(1,2) push 2m-2b-4（t非依存）・全ステップinc>=4）。cap差の因数分解形 20m-inc=2[(8-b-d)m+(b+2)(d+1)] から: b+d<=8 の12くさびペアは全 m>=m0 で可視（不滅。傾き2(8-b-d)>=0・切片2(b+2)(d+1)>0 の一行全称代数で証明、ペア毎oracle証明も併用。K2333の83本のimmortal rayのうち12本が証明済みに昇格し、K2334の28本・K2335の9本と合わせ累計49/83）、b+d>=9 は m<=(b+2)(d+1)/(b+d-8) まで可視で death_m=floor((b+2)(d+1)/(b+d-8))+1（K2330 R5死亡法則のこのテンプレートでの全称証明）。window分類（D3b全称整数代数）: G(b,d)=(b+2)(d+1)-(b+d-8)(b+d+5) とおくと window非空⟺G>=0・長さfloor(G/(b+d-8))+1・1点window⟺0<=G<b+d-8。Gはくさび上で凹2次式 -b^2+(b+d-1)b-(b+d)^2+5(b+d)+42 でbについて厳密減少（増分<=-3）するため分類はcorner b=ceil((b+d+1)/2) に帰着: s=b+d偶数2k>=12はcorner -3k^2+9k+40<0（k減少性込み）で全window空、s奇数2k+1>=13はcorner -3k^2+6k+45<0で全window空、s∈{9,10,11}の厳密表からwindowedペアはちょうど8本（(5,4),(6,3),(7,2),(8,1)長さ22,19,14,7・(6,4),(7,3)長さ6,4・(8,2),(6,5)）で、うち1点windowはちょうど2本 (8,2)@m=15 と (6,5)@m=16（ともにG=0、可視点は定義域端m0そのもので inc(m0)==20*m0 が厳密一致: 300=cap・320=cap）。よってテンプレートの m<=110 census足跡は18 ray（12 immortal+6 windowed）+2 singleton=20正準グループに完全確定し、published b4-log の2つのsingletonグループがcap代数の構造的帰結であることが確定（K2334の2 singleton・K2335の0 singletonと対照的な3例目のパターン）。新技法: (1) くさび形定義域 b>=d+1 を表現する DomW（r_minus_d計画）をDomサブクラスとして初使用（published blob無改変）——F(b,d,m)がd>=bでいかなるmについても妥当なブロック状態でないこと（block0/block1 gap b+1-d<=1<2、W2全称定理）により、census格子のくさび関係 d<=b-1 がこのテンプレートでは構造的定理になった（K2335のc==bが有限開示だったのと対比的な認識論的向上）。(2) 合成のtight性: (1,2)ループのno-merge条件 b>=t+2 がt=0..d-1で回ることと、worst corner t=d-1の m>=b+d+5 がちょうど大域定義域m0と一致（くさびと定義域が同じ恒等式からtight）。(3) m=m0-2でも停滞しない（K2335のx==y衝突停滞と対照的）: 文法は完走するが3ブロック状態への最後の(1,2) push（inc 8m+2d）で族レジームを離れる（E1b全称補題・regime exit）。m=m0-1では最後のpushがblock2を消滅させ3ブロック状態 ((-1-b,-1-b),(-d,-d),(3,4m)) に到達（E1・最後のinc 2d+4）。Fが妥当なブロック状態なのは m>=b+d+5 のときかつそのときに限る（E2: block2長恒等式 m-b-d-5。K2331 step 5のcensus端法則 mlo==m0 が構造的帰結）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, wedge-domain, window-classification, singleton-structure]
aliases: [b4t18-template-universal, 18-ray-template-proof, l3-b4t18-1315z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が45族テンプレートの第3位として特定した (0,0),(0,1),(1,1),(1,2)（18 ray・可変count位置[1,3]・hull_dim 2）の全称証明。step 3の閉形式 inc=(2b+2d+4)m+(-2bd-4d-2b-4)（hull座標 (b,d)）とstep 5の m0=5+b+d が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式 m-b-d-5 の構造的帰結。censusメンバーの格子関係 d<=b-1（18/18）がW2により構造的定理に昇格（K2335のc==bは有限開示のまま）。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則がこのテンプレートでは全称証明の帰結（因数分解形 20m-inc=2[(8-b-d)m+(b+2)(d+1)] から death_m=floor((b+2)(d+1)/(b+d-8))+1）。K2331 step 2の146/146観測のこのテンプレート分（6 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）を使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/Ds・K2332 push-chain・K2334/K2335テンプレートと同じ。新たにDomサブクラス DomW（r_minus_d計画・くさび形定義域）を初使用。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2334
    note: "67-rayテンプレートに続く4つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成帰納+inc望遠鏡+norm恒等式+cap代数）。K2334は2つの1点可視singleton（death=m0+1型）を持ったのに対し本項の2 singletonはG=0型（可視点=定義域端m0・inc(m0)==cap厳密一致）で構造が異なる。"
  - type: related
    target: K2335
    note: "30-rayテンプレートに続く同手法の証明。相違点: (1) K2335のcensus格子関係c==bは有限開示だったが、本項のくさびd<=b-1はW2で構造的定理（schema状態の妥当性そのものがくさびを強制）、(2) K2335は条件付きmerge（t=b-1）をDom r_minus_sで解決したのに対し本項はmerge不要（d<=b-1でループがmerge前に終了）、(3) K2335のm0-2はx==y停滞だったのに対し本項はregime exit（E1b・停滞なし）、(4) K2335はsingleton 0・K2334は2（death=m0+1型）・本項は2（G=0型）で3テンプレート3パターンのsingleton構造が確定。累計で226 clean ray中115 ray・83本中49本のimmortal rayが証明済みに。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数）のうち本テンプレートは傾き2b+2d+4で12本（(2,1)..(7,1),(3,2)..(6,2),(4,3),(5,3)・傾き10,12,14,16,18,20）を担当し、この12本の不滅性が観測から全称証明へ昇格。残り34本は未証明（immortality conjectureは引き続き部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214/scripts/l3_b4t18.py
    role: verifier
    note: "証明スクリプト（B4T18PROOF_OK checks=11,162、2回実行byte-identical、約20秒）。L1-L4段階補題（4変数MP環(m,r,d,s)=(m,b,d,t)・corner oracle）・W1/W2くさび補題（DomW r_minus_d計画初使用・published Domのサブクラスでblob無改変）・E1/E1b/E2 edge補題・D1-D3恒等式・D3b window分類整数代数（凹性+corner負値・全称）・12ペア不滅oracle証明+一行全称代数・2,692 windowedペア死亡点sweep（うち2,684空window）・R1 replay 2,244点+edge 66点+exit 66点・R2 census biconditional 95,082点（m0<=110の全くさび(b,d)・可視1,272状態・可視ペアちょうど20・2 singleton一致・0不一致）・R3 published b4-logとの20グループtie-in（18 ray+2 singleton・singleton inc==cap厳密一致）。依存はpin済みpublished blob（0930z q20_extract/pair_push_family、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214/output/b4t18_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ11件・R1/R2/R3統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214/output/l3_b4t18_stdout.txt
    role: output
    note: "記録された実行stdout（1回目・2回目とbyte-identical確認済み・stderrも同一）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ（くさび形定義域のDomW表現・W2構造的定理としての格子関係・合成のtight性・E1b regime exit・D3b window分類・可視性双条件の意味論的議論の開示）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット5ファイルと依存blob（0930z scripts 2本・1145z b4-log.json）のsha256 pin。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの第3位の族（18 ray）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1) を1回、(1,2) を d 回（各pushは現在状態のブロックindex (i,j) に作用）。族の定義域はくさび形 2<=b, 1<=d<=b-1 で、これがcensus格子関係（18/18メンバーが d<=b-1）と一致する。d>=b の文法は (1,2)ループのt=b-1でwandering singletonがblock0へmergeし（K2335のL4bと同じ状態 M(b) に到達）別レジームへ続く。他テンプレートの担当域であり本項の範囲外。

## 先行結果との関係

- K2331 step 3はこのテンプレートの閉形式（state端点・inc）をcensus可達メンバー上でfitにより確定していた（computed・hull座標系 (b,d)）。本項はその全称昇格: 補題L1-L4がm>=m0で文法replayを記号的に再現し、閉形式が多項式恒等式として証明された。
- K2331 step 5の自然定義域法則（18 rayテンプレートは m>=5+b+d）とcensus端法則（mlo==m0）のうち、このテンプレート分がE2（block2長恒等式 m-b-d-5）で構造化された。
- K2333のimmortality conjectureはこのテンプレート（12/83本）で証明された。K2334・K2335と合わせ49/83。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分6本が全称証明に含まれた。
- published b4-logの2つのsingletonグループ (8,2)@m=15・(6,5)@m=16（26 singletonのうち2本）が、因数分解cap代数のG=0ケースとして全称的に決定された。3テンプレートのsingleton構造が3パターン（K2334: death=m0+1型2本、K2335: 0本、K2336: G=0型2本）確定した。

## 対象範囲

すべての b>=2, 1<=d<=b-1, m>=b+d+5（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<b+d+5 では F は妥当な状態ではなく（E2: block2長 m-b-d-5）、m=m0-1 では文法は完走するが3ブロック退化状態に到達し（E1）、m=m0-2 では文法は完走するが族レジームを離れる（E1b・停滞なし）。d>=b の文法も範囲外（mergeして別レジーム・W2によりschema状態は不妥当）。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L4 はすべて4変数MP環（m,b,d,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332/K2334/K2335テンプレート）。L1-L3はK2335と同一の状態族（B(t), E(0)）、L4はK2335のL4aと同一の非mergeループ（Dom r_minus_s=2）。合成はt=0..d-1でL4を回すもので、worst corner t=d-1のdomain m>=b+d+5が大域m0とちょうど一致（tight）、no-mergeリンク b>=t+2 がくさび b>=d+1 とちょうど一致（tight）。
2. くさび補題 W1/W2: DomW（Domのサブクラス・plan で r:=d+1+R' の後 d:=1+D'）により、くさび上でFが妥当なブロック状態であること（W1）と、d>=b では block0/block1 gap b+1-d<=1<2 によりFがいかなるmについても不妥当であること（W2）がともに全称証明された。census格子のくさび関係が構造的定理になった点がK2335（c==b有限開示）との認識論的相違。
3. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
4. cap代数 D3: 20m-inc=2[(8-b-d)m+(b+2)(d+1)] が多項式恒等式（両項とも線形形の積という因数分解形）。b+d<=8の12ペアは傾き2(8-b-d)>=0・切片2(b+2)(d+1)>0 の一行全称代数で不滅（ペア毎oracle証明12本も併用）。b+d>=9の死亡点は恒等式の整数論として厳密。
5. D3b window分類（全称）: G(b,d)=(b+2)(d+1)-(s-8)(s+5)（s=b+d）はくさび上で凹2次式 -b^2+(s-1)b-s^2+5s+42 で、bについて厳密減少（増分 s-2-2b<=-3）。分類はcorner b=ceil((s+1)/2) に帰着し、s偶数2k>=12は -3k^2+9k+40<0（k>=6・負のk増分）、s奇数2k+1>=13は -3k^2+6k+45<0 で全window空。s∈{9,10,11}の厳密表でwindowedペア8本・1点windowちょうど2本 (8,2),(6,5)（ともにG=0・inc(m0)==cap厳密一致）。
6. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 2,244点（完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）+R1b edge 66点（m0-1で3ブロック状態到達・最後のinc 2d+4）+exit 66点（m0-2でregime exit状態・最後のinc 8m+2d・F未到達）、R2 公開q20_extract.bfsによるcensus biconditional 95,082点（m0<=110の全くさび(b,d)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・可視1,272状態・可視ペアちょうど20・うち2ペアは1状態singleton（(8,2),(6,5)・D3bと一致）・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（20正準グループ=18 ray+2 singletonが可視(b,d)集合と完全一致・mlo==m0・くさびcount・inc==閉形式・mhi==予言（immortal 110/windowed death-1/singleton m0）・連続性・singleton inc==cap厳密一致）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟹ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2・K2334 R2・K2335 R2と同じ開示）。
- 対象はこの1テンプレートのみ（くさび族）。83本のimmortal rayの残り34本（他41テンプレート）・3 quasi ray・26 singletonのうち24本は未証明。immortality conjecture全体はopen。
- d>=b の文法のレジーム（merge後）は本項の範囲外（有限実験で開示済み・他テンプレートの担当域）。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
