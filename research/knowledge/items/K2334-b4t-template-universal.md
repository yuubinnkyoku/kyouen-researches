---
id: K2334
title: "定理（67-rayテンプレート族 (0,0),(0,1)^b,(1,1),(2,2)^d の全称記号証明）: 任意の b>=1, d>=1, m>=b+2d+5 で文法 T(b,d) が W(m) 上で完走（skipなし）し F(b,d,m)=((-1-b,-1-b),(0,d),(d+2,m-3-b-d),(m-1-b-d,4m)) に厳密到達すること。総incは (4+2b+2d)m+(-4-2b-6d-2bd-2d^2)（ステップinc: seed 2m・各(0,1)push 2m（t非依存）・(1,1)push 2m-2b-4・(2,2)push #(t+1) 2m-8-2b-4t・全ステップinc>=4）。incは状態量 norm(F)-norm(W) なので census(20m) 所属 ⟺ inc<=20m であり、cap差 20m-inc=2[(8-b-d)m+2+b+3d+bd+d^2] から可視窓が完全決定される: b+d<=8 の28パラメータペアは全 m>=m0 で可視（不滅。K2331/K2333 の83本のimmortal rayのうち28本が証明済みに昇格）、b+d>=9 は m<=(2+b+3d+bd+d^2)/(b+d-8) まで可視で death_m=floor((2+b+3d+bd+d^2)/(b+d-8))+1（K2330 R5死亡法則のこのテンプレートでの全称証明）。F(b,d,m) が妥当なブロック状態であるのは m>=b+2d+5 のときかつそのときに限り（block2長の恒等式 m-b-2d-5。K2331 step 5のcensus端法則 mlo==m0 がこのテンプレートでは構造的帰結に）、m=m0-1 では文法は完走するが最終(2,2)pushがblock2を消滅させ3ブロック状態 ((-1-b,-1-b),(0,d),(d+3,4m)) に到達する（schema状態はm0未満で存在しない）。系としてテンプレートの m<=110 でのcensus足跡は69正準グループ（67 ray + 2 singleton）と完全確定: 2つのsingletonは (b,d)=(4,10)@m=29 と (1,15)@m=36 で、ともに death_m=m0+1 のwindowed ray（可視mがちょうど1点）であり、published b4fam表（45テンプレート・229 ray/quasi）のsingleton除外の補完。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, family-template, universal-proof, census-visibility, immortality-conjecture, death-law, census-edge-law, affine-m-rays]
aliases: [b4t-template-universal, 67-ray-template-proof, b4-largest-family-universal, l3-b4t-1240z]
relations:
  - type: extends
    target: K2331
    note: "K2331 step 2が45族テンプレートの最大として特定した (0,0),(0,1),(1,1),(2,2)（67 ray・可変count (b,d)）の全称証明。step 3の閉形式 inc=(4+2b+2d)m+(-4-2b-6d-2bd-2d^2) とstep 5の m0=b+2d+5 が本項で記号証明された（fit→proof昇格）。step 5のcensus端法則 mlo==m0 はblock2長恒等式の構造的帰結。さらに本項はb4fam表の対象外だった26 singletonのうち2本 ((4,10)・(1,15)) をこのテンプレートのwindowed ray（death=m0+1・1点可視）として会計に追加し、足跡を69グループに確定した。"
  - type: extends
    target: K2330
    note: "K2330 R5の死亡法則 death=floor(-b/(a-20))+1 がこのテンプレートでは全称証明の帰結（a=4+2b+2d, b_int=-4-2b-6d-2bd-2d^2 を代入すると floor((2+b+3d+bd+d^2)/(b+d-8))+1 に一致）。K2331 step 2の146/146観測のこのテンプレート分（41 windowed ray）が証明済みに。"
  - type: depends_on
    target: K2318
    note: "証明機械は0930zキットの pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber sum_shift・norm_state）をそのまま使用（pin済みblob・相対import）。単一段階補題の構成はK2318 DX/DsおよびK2332 push-chainと同じテンプレート。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS のcensus意味論（inc=状態量・可視性⟺inc<=cap 20m）の上に可視性主張を置く。全ステップinc>=4が機械検証済みのため累積incは単調増加。"
  - type: related
    target: K2332
    note: "K2332（push-chain族）に続く2つ目のテンプレート全称証明。同じ構成法（単一段階補題+合成帰納+inc望遠鏡+norm恒等式+cap代数）。K2332が単一パラメータkだったのに対し本項は2パラメータ (b,d)・4変数MP環（m,b,d,t）。"
  - type: related
    target: K2333
    note: "K2333のimmortal census（83本・傾き全偶数{8:1,10:4,12:5,14:12,16:15,18:22,20:24}）のうち本テンプレートは傾き4+2(b+d)で28本（b+d=2..8の各s-1本）を担当。この28本の不滅性が観測（m<=130窓）から全称証明へ昇格。残り55本のimmortal rayは他テンプレートであり未証明のまま（immortality conjectureは本項では部分解決）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214/scripts/l3_b4t.py
    role: verifier
    note: "証明スクリプト（B4TPROOF_OK checks=11,489、2回実行byte-identical、約1秒）。L1-L4/E1/E2段階補題・D1-D3恒等式・28ペア不滅oracle証明・2,676 windowedペア死亡点sweep・R1 replay 8,704+256点・R2 census biconditional 95,082点（m0<=110の全(b,d)）・R3 published b4-logとの69グループtie-in。依存はpin済みpublished blob（0930z q20_extract/pair_push_family/family_visibility/anchor_ladders、1145z b4-log.json）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214/output/b4t_output.json
    role: output
    note: "機械ログ（定理サマリ・補題ログ・R1/R2/R3統計・エピステミック開示入り）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214/output/l3_b4t_stdout.txt
    role: output
    note: "記録された実行stdout（1回目・2回目とbyte-identical確認済み）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ（L1-L4の不変式とmerge構造・合成帰納の明示的記述・可視性双条件の意味論的議論の開示）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット4ファイルと依存blob（0930z scripts 4本・1145z b4-log.json）のsha256 pin。"
---

## 命題

冒頭titleのとおり。対象はK2331が4ブロックleftoverの226 clean rayを45族テンプレートに集約したうちの最大族（67 ray・全229 ray/quasiの29%）。文法は push-chain 形式: seed (0,0)、(0,1) を b 回、(1,1) を1回、(2,2) を d 回（各pushは現在状態のブロックindex (i,j) に作用）。

## 先行結果との関係

- K2331 step 3はこのテンプレートの閉形式（state端点・inc）をcensus可達メンバー上でfitにより確定していた（computed・lattice-restricted）。本項はその全称昇格: 補題L1-L4がm>=m0で文法replayを記号的に再現し、閉形式が多項式恒等式として証明された。incの普遍形はK2331 step 4の注意（fit inc多項式はlattice-restricted）を実装レベルで解消する形で norm(F)-norm(W) として導出。
- K2331 step 5の自然定義域法則（m0=c0+Σci·vi・67 rayテンプレートは m>=b+2d+5）とcensus端法則（mlo==m0・204/204観測）のうち、このテンプレート分がE2（block2長恒等式）で構造化された。
- K2333のimmortality conjecture「傾き<=20の4ブロックアフィンrayは全mで生存」は、このテンプレート（28/83本）で証明された。残り55本は他の44テンプレートに属し、本項の手法（テンプレート毎の補題チェイン）がそのまま適用可能なはずだが未実施。
- 死亡法則（K2330 R5・K2331 step 2の146/146観測）のこのテンプレート分41本が全称証明に含まれる。

## 対象範囲

すべての b>=1, d>=1, m>=b+2d+5（W(m) の定義域でm>=1）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。m<b+2d+5 では F は妥当な状態ではなく（block2長が負）、m=m0-1 では文法は完走するが3ブロック退化状態に到達する（E1）。m0-1未満の挙動（skip・5ブロック状態など）は本項の範囲外。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L4 はすべて4変数MP環（m,b,d,t・正確なFraction係数）上の機械検証（sym_apply_poly と Dom/Oracle corner-substitution、K2318/K2332テンプレート）。各補題は有効性・衝突回避・inc>=4・apply像一致・到達状態の恒等式を証明。E1はm=b+2d+4の対角線上の退化補題、E2はblock2長恒等式。
2. 合成帰納: L1-L4の適用domainの最悪corner（L4のt=d-1でm>=b+2d+5）が大域domainとちょうど一致（tight）することから、軌跡の完全分類を得る（README「Composition argument」に明示記述）。これが唯一のメタレベル議論。
3. inc総和は2経路で独立検証: D1望遠鏡（sum_shift/Faulhaber）とD2 norm恒等式。D2によりincが状態量であることが確定し、census所属が inc<=20m に還元される。
4. cap代数 D3: 20m-inc=2[(8-b-d)m+2+b+3d+bd+d^2] が多項式恒等式。b+d<=8の28ペアは各々oracleで全m>=m0にわたり非負（ペア毎の全称証明・計28本）。b+d>=9の死亡点は恒等式の整数論として厳密（sweepは開示済みの有限確認）。
5. 有限tie-in（computationとして開示）: R1 公開q20_extract.sym_applyによるreplay grid 8,704点+edge 256点（完走・状態・ステップinc・総inc・norm望遠鏡・0不一致）、R2 公開q20_extract.bfsによるcensus biconditional 95,082点（m0<=110の全(b,d)・m∈[m0,110]・所属⟺inc<=20m・BFS inc==閉形式・0不一致。「<=」方向はbfs予算完全性の意味論的議論に依存しREADMEに開示）、R3 published b4-log.jsonとのtie-in（69正準グループが可視(b,d)集合と完全一致・mlo==m0・inc係数==閉形式・mhi==予言・連続性）。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、合成自体は証明支援系で形式化していない）。
- 可視性双条件の「inc<=cap ⟹ census所属」方向は公開bfsコードの予算完全性という意味論的議論に依存（K2332 S2と同じ開示）。
- 対象はこの1テンプレートのみ。83本のimmortal rayの残り55本（他44テンプレート）・3 quasi ray・26 singletonのうち24本は未証明。immortality conjecture全体はopen。
- 可視性はK2310のcensus意味論（cap 20m）に相対。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
