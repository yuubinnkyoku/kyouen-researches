---
id: K2332
title: "定理（push-chain族 (0,0),(1,1)^k の全称記号証明）: seed (0,0) と k回の (1,1) push（常に現在状態の第2ブロックに作用）からなる文法 G_k は W(m)=((0,m-1),(m+1,4m)) 上で完走するのがちょうど m∈{2k}∪[2k+2,∞)（k≥0・m≥1）。完走時の終状態は3スライスに分かれる: 一般スライス m≥2k+3 は A(k)=((-1,k-1),(k+1,m-k-2),(m-k,4m))、境界スライス m=2k+2 は F2=((-1,k-1),(k+2,4m))、縮退スライス m=2k は4ブロック F4=((-1,k-2),(k,k),(k+2,8k-1),(8k+1,8k+1))（k≥1）。総incは一般・境界が 2(k+1)(m-k)、縮退が 2k²+16k（k=1は18）。ステップincは seed 2m・ループpush t が 2m-4t-4・消滅push が 4・縮退の最終push が 14k。census可視性（K2310意味論で inc≤20m）は cap差の厳密因数分解 20m-2(k+1)(m-k)=2(k(k+1)-(k-9)m)、20(2k+2)-2(k+1)(k+2)=2(18-k)(k+1)、40k-(2k²+16k)=2k(12-k) から: 一般スライスは k≤9 で不滅、k≥10 は m≤k(k+1)/(k-9)（窓非空⟺k≤17、k=10はm≤110で公開census窓境界と一致）、境界は k≤18、縮退は k≤12、k≥19 は可視スライスなし。非完走時の停滞状態も確定: m=2s+1（k≥s）は A(s-1) のブロック1=(s,s) 単点、m=2j（k≥j+1）は F4(j) のブロック1=(j,j) 単点、m=1 は seed のブロック0=(0,0)。停滞状態の総incは閉形式（奇数 2s(s+2)・偶数 2j²+16j・m=1 は 0）で、census可視性は cap差 20(2s+1)-2s(s+2)=2(s(18-s)+10) と単調性恒等式 g(s+1)-g(s)=17-2s（g(18)=10>0・g(19)=-9<0）より奇数は s≤18（m≤37）・偶数は j≤12（m≤24）・m=1 は常に可視、したがって m≥38 の census(20m) にこの族の停滞状態は一切現れない（S2、1220z in-place拡張）。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, push-chain, universal-proof, census-visibility, census-window-boundary, completion-biconditional, affine-slices, cap-algebra]
aliases: [chain-family-universal, push-chain-completion-biconditional, chain-life-windows, l3-chain-1145z]
relations:
  - type: extends
    target: K2330
    note: "K2330 S5 は push-chain族を有限replay（2,118点・COMPUTED・全称証明はNOT provided）で検証していた。本項はその全称昇格: 完走・終状態・inc閉形式・可視窓がすべて機械検証済みの単一段階補題（L1-L6・コーナーC1-C4）と厳密多項式恒等式（D1-D7）+ 帰納で証明された。k=10（inc=22m-220）の寿命m=110＝公開窓境界、縮退の生存k∈[1,12]、k≤9不滅もすべて証明の帰結。"
  - type: depends_on
    target: K2318
    note: "証明機械は 0930z kit の pair_push_family.py（MP多項式環・Dom/Oracle corner-substitution・sym_apply_poly・Faulhaber G3/sum_shift・norm_state）をそのまま使用（pin済みblob、相対import）。単一段階補題の構成は K2318 DX/Ds と同じテンプレート。"
  - type: depends_on
    target: K2310
    note: "Theorem VIS の census意味論（census=inc の sublevel set、可視性⟺inc≤cap 20m、incは状態量）の上に可視性主張を置く。ステップinc≥4が全段階で機械検証されているため累積incは単調増加で終状態が最大。"
  - type: related
    target: K2315
    note: "一般スライス（m≥2k+3）の終状態・ステップinc・総inc・可視窓は Theorem PP の d=1 列（T列）と厳密に一致する: P(k,1) に至る PP の文法（entry (0,0),(1,1) + r-loop (1,1) を k-1 回、計 k+1 push）は G_k と同一で、P(k+1)=A(k)、inc (k+1)·1·(2m-2k)=2(k+1)(m-k)、可視窓 m≤k(k+1)/(k-9) は K2315+K2310 (VIS) の d=1 値。この部分は K2315 で既に全称証明済み（本項は独立機械での再証明、R1 replay が有限側で整合）。K2332 の新規部分は K2315 の領域（m≥2k+3 の正方向到達のみ）の外側: 完走双条件 C と停滞状態分類 S、境界スライス m=2k+2（F2・窓 k≤18）、縮退スライス m=2k（F4・inc 2k²+16k・窓 k≤12）。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-chain-universal-1145z-20261214/scripts/l3_chain.py
    role: verifier
    note: "証明スクリプト（CHAINPROOF_OK checks=299、2回実行byte-identical、~1.1秒）。L1-L6/C1-C4段階補題・D1-D10恒等式（D8-D10はS2停滞inc・可視窓、1220z in-place拡張）・R1 replay grid（k∈[0,30]×m∈[1,200]∪{500,1000}・6,262点・停滞総inc閉形式含め0不一致）・R2 census biconditional（m∈[1,110]・3,410点・停滞窓照合含め0不一致）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-chain-universal-1145z-20261214/output/chain_output.json
    role: output
    note: "定理サマリ・補題ログ・窓表（k≤30）・停滞可視性（stuck_visibility: 奇数 s≤18・偶数 j≤12・m≥38系）・replay統計（visible finals 2,140）・エピステミック開示入り。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-chain-universal-1145z-20261214/output/l3_chain_stdout.txt
    role: output
    note: "記録された実行stdout（1回目）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-chain-universal-1145z-20261214/README.md
    role: documentation
    note: "定理表示・証明アーキテクチャ・合成帰納の明示的記述・S2停滞可視性セクション（bfs予算完全性の開示含む）・K2330 S5/K2315 T列との整合（非重複）・再現手順。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-chain-universal-1145z-20261214/MANIFEST-sha256
    role: manifest
    note: "キット内全ファイルと依存blob（0930z q20_extract.py/pair_push_family.py/family_visibility.py/anchor_ladders.py）のsha256 pin。"
---

## 命題

冒頭titleのとおり。文法は push-chain 形式 (i≤j≤i+2, i広義単調) の最も基本的な形で、K2330/K2331 がcensus残差の文法構造の基本要素として観測した族のうち、単一パラメータkのもの。

## 先行結果との関係

一般スライス（m≥2k+3）の終状態 A(k)・ステップinc・総inc・可視窓は Theorem PP（K2315）の d=1 列（T列）と厳密に一致する: P(k,1) に至る PP の文法（entry (0,0),(1,1)、r-loop (1,1) を k-1 回、計 k+1 push）は G_k と同一で、P(k,1)=A(k)、inc=(k+1)·1·(2m-2k)=2(k+1)(m-k)、可視窓 m≤k(k+1)/(k-9) は K2315 と K2310 (VIS) の d=1 値である。よって一般スライスの主張は K2315 で既に全称証明済みであり、本項はそれを独立の機械で再証明し、R1/R2 の有限replayが整合を確認した。本項の新規寄与は K2315 の領域（m≥2k+3 の正方向到達）の外側にある: 完走双条件 C（m≤2k+1・m≠2k での非完走）と停滞状態の完全分類 S、境界スライス m=2k+2（F2・窓 k≤18）、縮退スライス m=2k（F4・inc 2k²+16k・窓 k≤12）。縮退 F4(k) は k≤12 で inc 2k²+16k≤40k より census 可視であり、4ブロック残差の有限census分解（K2331/K2333）と接続する（文法側からの全称到達証明は本項が提供）。

## 対象範囲

すべての k≥0 と m≥1（W(m) の定義域）。量化は全称。座標系・census意味論は公開プロトコル（相対座標A=0、cap 20m、skip条件 x==y または x==y+2）に固定。

## 現在の根拠

機械検証済み証明（kit READMEの証明アーキテクチャ参照）:

1. 単一段階補題 L1-L6 はすべて多項式端点上の機械検証（MP環上の sym_apply_poly と Dom/Oracle corner-substitution、K2318テンプレート）。各補題は有効性・適用厳密性・inc≥4・到達状態の恒等式を証明。
2. コーナー C1-C4（m=1,2）は定数代入で同一機械で検証。
3. inc総和は2経路で独立検証: ステップ望遠鏡 D1-D3（sum_shift/Faulhaber）と norm恒等式 D4（norm(終状態)-norm(W)=閉形式）。
4. cap代数 D5-D7: 3つのcap差がそれぞれ 2(k(k+1)-(k-9)m)、2(18-k)(k+1)、2k(12-k) に厳密因数分解されることを多項式恒等式として検証。k≤60 の窓端は有限掃引（開示済み・恒等式から導出される整数論の確認）。
5. 合成帰納: A(t) の3分岐（m≥2t+5 ループ・m=2t+4 消滅・m=2t+3 停滞）が t について単調で網羅的であることから、軌跡の完全分類を得る（README「Composition argument」に明示記述）。これが唯一のメタレベル議論で、使用する不等式はすべて機械検証済み領域条件。
6. 有限tie-in（computation として開示）: R1 公開 q20_extract.sym_apply による replay grid 6,262点（完走双条件・終状態・ステップinc・総inc・norm望遠鏡・停滞状態と深さと総inc閉形式、0不一致）、R2 公開 q20_extract.bfs による census biconditional 3,410点（m∈[1,110]、所属⟺inc≤20m・BFS inc==閉形式・停滞点は証明済み停滞窓とも一致、0不一致）。
7. S2（1220z in-place拡張）: 停滞状態の総inc閉形式は二重独立検証（奇数 2s(s+2) は D8望遠鏡と D9 norm恒等式、偶数 2j²+16j と m=1 の 0 は既証明の D3/D4c）。census可視性は D10 cap差 2(s(18-s)+10) と単調性恒等式 g(s+1)-g(s)=17-2s（g(18)=10>0・g(19)=-9<0、g は下に凸の放物線）より奇数は s≤18、偶数は D7 より j≤12、m=1 は常に可視。所属判定の「総inc≤cap ⟹ pool」方向は公開bfsコードの予算完全性（pool=総inc≤cap の到達可能状態集合、軌跡の単調性はステップinc≥4の機械検証済み事実）に依存するメタレベル議論で README の S2 セクションに開示。系: m≥38 の census(20m) にこの族の停滞状態は現れず、census可視な状態は完走終状態（V窓内）のみ。

## 限界

- 合成帰納はREADMEに明示した人間が読む議論（各段階は機械検証済みだが、k回の合成自体は証明支援系で形式化していない）。有限tie-inは有限計算であり全称証明の一部ではない。
- 可視性は K2310 の census意味論（cap 20m）に相対。他のcap値・他の座標系への拡張は本項の範囲外。
- 停滞状態のcensus所属は S2 で全称決定済み（奇数 s≤18・偶数 j≤12・m=1 常に可視）。ただし所属判定の「総inc≤cap ⟹ pool」方向は公開 bfs コードの予算完全性という意味論的議論に依存し、D5b と同様に per-s 符号掃引 s≤60 は証明済み恒等式の有限確認として開示。
- 11×11空盤はUNKNOWN、verdicts不消費、check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）、実行環境はscheduled taskでユーザーPCに到達不可。
