---
id: K2313
title: "THEOREM（アンカープッシュweb）: 残りcensusの浅い構造が2つの無限ラダー系で完全に編成される——4ブロック側は2パラメータweb S(a,b)(m)={-(a+1)}∪[1,h-1]∪[h+1,4m-1]∪{4m+b+1}（h=m+b-a、m≥2、2≤h≤4m-2、文法: W上の(0,1)基底+b回(2,3)+a回(0,1)、帯[2,4m-2]を保つ任意順・貪欲語あり、inc=(2a+6b+8)m+2ab+2a+2b+2、全ステップ≥4→VISでr=inc、可視領域閉形式、S(0,0)=X・S(k-1,k-1)=両アンカー・S(j,0)=L_j・S(0,j)=R_j）、3ブロック側は5本の1パラメータラダーTL/TR/BJ/BJp/BL（閉形式inc、単一繰り返しプッシュ）、そして完全≤2ステップシェルは16ラインに完全分類: 2出版T_t（T_0を含む）・W自体（ゼロinc帰還文法3種）・12ラダーrungライン（13rung名、BJ_0=BJp_0のラインは2名を持つ）・新残りラインY(m)=[-1,0]∪[2,m-1]∪[m+1,4m-2]∪[4m,4m+1]（文法(0,1)→(1,2)、inc=16m、16m≤20mが全m≥1で成立し**ライン全体がcap-20m可視（全称）**）——シェルに紛れラインなし、depth≤2の残りcensusはシェルラインの可視状態と厳密一致"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, anchor-push-web, ladder-families, census-reachability, closed-form-visibility, shell-completeness, rim-line]
aliases: [anchor-ladders, theorem-sw, theorem-t3, s-web, rim-line]
relations:
  - type: extends
    target: K2312
    note: "1ステップラインX(m)は孤立rungではなくweb S(a,b)のS(0,0)だった。S(a,b)はXと同じアンカー構造（左アンカー{-(a+1)}、右アンカー{4m+b+1}）を持ち、プッシュ補題（(2,3)でh→h+1、(0,1)でh→h-1、各プッシュは単一出版ステップ）を帯[2,4m-2]内の任意順で連鎖させられる: 中間状態は全てそれ自身web点S(i,j)なので、P1の記号プッシュ補題が語に沿って適用され、貪欲語（h<4m-2の間R、その後L）は定義域の全点で存在する。inc閉形式はFaulhaber多変数恒等式（P2）。S(k-1,k-1)=X_k（両アンカーラダー）、S(j,0)=L_j、S(0,j)=R_jという3つの1パラメータラダーはwebの格子線。"
  - type: extends
    target: K2310
    note: "Theorem VISの消費: 全システムで各ステップinc≥4（単調）→r=inc→可視メンバーはcap c·mでちょうど{inc≤c·m}（閉形式領域）。P5: [2,110]グリッド（a,b≤12）24,803ラダー点でcensus(20m)所属⟺inc≤20mが完全一致（3,082可視）。P6: cap-20m可視rungは閉形式領域と一致（S: a+3b≤5領域の9点、TL j≤8、TR j≤1、BJ j≤2、BJp j≤3、BL j≤2）。P7: 可視4ブロックラダー点は全てK2310出版ダンプ所属（12,978中1,500被覆）、可視3ブロックラダー点は再計算3ブロック残りcensus所属（R3 2,529中1,582ラダー点所属=1,473一意状態+109重複（BJ_0=BJp_0の両名計上）、一方向所属、残り1,056一意状態はラダー外）。H2: 出版ダンプ12,978状態のdepth分布（1..18、{1:109,2:868,...,18:1}）と、depth≤2残り==シェルライン可視状態の厳密一致（4ブロック: 全m≥2の9残りライン、3ブロック: m≥4の4残りライン、m∈{2,3}の10退化マージ状態とm=1の5退化状態は明示リスト）。"
  - type: related
    target: K2311
    note: "H3: 出版ダンプに含まれながらclassifyでHDヒットになる6状態は、ちょうどHD-kラインとLラダーの交点{L_{k-1}(k+1)}={L_j(j+2): j=0..5}で、可視性は2j²-6j-22≤0⟺j≤5（k≤6）の閉形式で説明される（機械検証済み）。HD-kラインとweb/Lラダーの交差構造が、K2311のk=1ラインと本webの接点。"
  - type: related
    target: K2303
    note: "残りcensusのブロック数別内訳（2/159, 3/2,529, 4/12,978, 5/8,863, 6/784, 7/1）のうち、4ブロック12,978の浅い部分（depth≤2、1,500+109+…）と3ブロック2,529の浅い部分（1,582）がラダー系で被覆された。残る深い部分（depth≥3）と5ブロック以上が次のターゲット。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-anchor-ladders-0540z-20261214/scripts/anchor_ladders.py
    role: verifier
    note: "検証キット（89チェック、2回実行byte-identical、約2秒）。P1: 出版sym_applyのLin（有理数線形形式）上への逐語ミラー、全比較を定義域多面体上で厳密に符号判定（頂点列挙+レイ検査、Fractions完全計算、不定はProofFailで中断）——基底・S両プッシュ・T3全10基底+プッシュ補題。P2: Faulhaber恒等式（S web・T3五ラダー・Y）。P3: 単調性（全ステップ≥4）→VISでr=inc。P4: 具象replay 18,003+12,348+8,620点、貪欲語は全prefixでweb上。P5-P7: census・dump・R3クロスチェック。H1: 完全≤2ステップシェル（23安定文法→16ライン完全分類）。H2: depth調査とdepth≤2一致。H3: HD∩L交点・m=1・ゼロinc帰還文法・(1,0)恒等スキップ。Y: rimラインinc=16m記号証明。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-anchor-ladders-0540z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-anchor-ladders-0540z-20261214/scripts/family_visibility.py
    role: verifier
    note: "出版pin（sha256 7dd6ffac...、K2310キットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-anchor-ladders-0540z-20261214/output/anchor-ladders-log.json
    role: log
    note: "機械ログ（全note・計数・H2退化状態リスト・H3の6状態リスト）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-anchor-ladders-0540z-20261214/README.md
    role: manifest
    note: "キットREADME（FINDING陈述・Theorem SW/T3/Y・H1シェル完全分類・機械チェック・再現手順・認識状態）。MANIFEST-sha256同梱。"
