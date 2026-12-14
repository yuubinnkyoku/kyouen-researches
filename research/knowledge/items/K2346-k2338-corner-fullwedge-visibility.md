---
id: K2346
title: "定理（K2338オフ格子コーナーの可視性分類の無限くさび全称化（proved）+ コーナー法則・エッジレジームのcensus窓外computed拡張）: gap関数 g(b,d,f)=20*m_corner-QF(b,d,f)（m_corner=b+d+f+6・QF=2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24）はくさび W={b>=d+1>=2, 1<=f<=d-1} 上で各座標について狭義単調減少であること: シフト恒等式 g(b+1,d,f)-g(b,d,f)=4-4b-2d-2f・g(b,d+1,f)-g(b,d,f)=6-4d-2b-2f・g(b,d,f+1)-g(b,d,f)=8-4f-2b-2d はそれぞれ全係数負のアフィン形式でW最小点(3,2,1)で値-14/-10/-6、よって g(b,d,f)<=g(b,2,1)=108-2b^2（d,f単調性+恒等式の機械検証）で g>=0 は b<=7 を含意し、完全候補ボックス b∈[3,7]・d∈[2,b-1]・f∈[1,d-1]（35点）の全列挙により g>=0 は無限くさびW全体でちょうど14点: (3,2,1)g90・(4,2,1)g76・(4,3,1)g64・(4,3,2)g54・(5,2,1)g58・(5,3,1)g44・(5,3,2)g32・(5,4,1)g26・(5,4,2)g12・(6,2,1)g36・(6,3,1)g20・(6,3,2)g6・(6,4,1)g0・(7,2,1)g10——f=2の4点がpublished K2338 singleton（K2345 S4）、f=1の10点がpublished証明済み側点（K2345 S5）とbyte-equal、W上に他の可視コーナーは存在しない。加えてcomputed: コーナー法則（完走+コーナー状態((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m))+QF二次形式）とエッジレジーム（X' pre-corner・開放ray k=1..5）は完全くさび領域 m_corner<=150（78,684点・うち49,648点がcensus窓 m<=110 の外側）で0失敗、疎遠方スライス（(d,f)=(2,1) 切片 b<=991・対角 (k,k-1,k-2) k<=332・極値5点・max m_corner=1000・合計1,324点）でも0失敗。"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, b4-leftover, singleton-structure, census-visibility, off-lattice-corner-law, monotonicity-kill, infinite-wedge, quadratic-inc-form, edge-regime, open-ray-slope, k2338-ol-promotion]
aliases: [k2338-corner-fullwedge, fullwedge-visibility, l3-k2338-corner-fullwedge-1745z]
relations:
  - type: extends
    target: K2345
    note: "K2345 S5の可視性半分（220点box・computed）を無限くさびW全体の全称定理に昇格: 可視14点のリストはpublished S5とbyte-equalだが、その成立域が『box内に他なし』から『W全体（無限）に他なし』に拡大した。S3/S8のコーナー法則・エッジレジームの証拠基盤も220点→完全領域78,684点（m_corner<=150）+疎1,324点（max 1000）に拡張（census窓外49,648点を含む）。1740z xcheckのFINDING 1（domain undercount）で指摘された28,816の未カバー点を含む完全領域で正の残滓が確認済み。"
  - type: related
    target: K2338
    note: "K2338文法のオフ格子くさびスライス f<d のコーナー可視性が全称決定された。K2338-OL全称昇格（K2345が次課題として掲げた(c)可視性関数の単調性kill）のうち可視性半分が本項で証明済みとなり、残るは(a)完走+コーナー状態到達・(b)QF恒等式化・(d)X'/開放rayレジームの全称化。"
  - type: related
    target: K2344
    note: "K2344 OL3（可視性関数V(b,e,f)の単調性による可視コーナー2点の全称決定）のK2338側直接類型: 同じ『gap関数の座標毎狭義単調減少+有限ボックス列挙』パターンで可視点集合が全称決定される。K2338-OL昇格に使うべき機構（MP環・コーナーオラクル・d_minus_s）はK2344で確立済みで、可視性キルは本項で供給済み。"
  - type: depends_on
    target: K2310
    note: "可視性の意味論（可視⟺inc<=cap 20m・VIS定理）は純算術命題『g>=0』のコーナー解釈に必要。本項の定理自体はgの算術的分類でありVISに依存しないが、『可視コーナー』の読みはVIS+コーナー状態のm_corner存在（完走）を経由する。"
  - type: depends_on
    target: K2314
    note: "b4-log.json（sha256 c32c178b...）をpin済み入力として使用: W2の14点とpublished S5集合の照合、W6のsingcensus_output.json（66c5e64f...）とのpublished一致検証に使用。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/scripts/k2338corner_fullwedge.py
    role: verifier
    note: "K2338FW_OK checks=451 failures=0、2回実行byte-identical（stdout/stderr/output JSON）、~77秒。W0依存pin 2件・W1シフト恒等式の記号検証（モノミアル辞書多項式エンジン・厳密整数係数）+9x7x6 box数値確認・W2完全候補ボックス35点全列挙とpublished S5 byte-equal照合・W3完全くさび領域 m_corner<=150 のコーナー法則78,684点・W4同領域エッジレジーム・W5疎遠方スライス1,324点（max m_corner=1000）・W6 published出力との一致。プロトコルコアは1740z xcheckと同じ独立再実装（published verifierからのimportなし）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/output/fw-log.json
    role: output
    note: "機械ログ（W1恒等式の文字列表現・W2の14点表(b,d,f,m_corner,gap)・W3/W4/W5の点数と失敗数・W6 published一致フラグ）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214/README.md
    role: documentation
    note: "定理の証明スケルトン（W1記号的単調性→W2有限ボックス）、epistemic precision note（純算術命題と『可視コーナー』解釈の区別）、computed拡張の記録、自己開示（psub_var置換バグをW1恒等式検査が事前検出）。"
---

## 命題

冒頭titleのとおり。証明済み部分（W1+W2）: gap関数 g=20*m_corner-QF の無限くさび W={b>=d+1>=2, 1<=f<=d-1} 上での可視点集合がちょうど14点に全称決定されること。computed部分（W3-W5）: コーナー法則とエッジレジームのcensus窓外（m_corner<=150完全領域+疎遠方max 1000）拡張。

## 証明（W1+W2・機械検証済み）

- **W1（記号的単調性）**: 3つのシフト恒等式はモノミアル辞書による厳密多項式エンジンで検証（gの展開はQFの既知閉形式から独立に導出）。各差は全変数係数が負のアフィン形式なので、W上の最大値はW最小点(3,2,1)で達成され、値は-14/-10/-6<0。よってgはW上で各座標に狭義単調減少。
- **W2（有限ボックス列挙）**: d,f単調性から g(b,d,f)<=g(b,2,1)、そして g(b,2,1)=108-2b^2（恒等式検証済み）から g>=0 ⟹ b<=7。完全候補ボックス b∈[3,7]・d∈[2,b-1]・f∈[1,d-1]（35点）を全列挙し、g>=0 はちょうど14点。14点の(b,d,f,m_corner,gap)表はfw-log.jsonのW2に固定。f=2の4点==published K2338 singleton、f=1の10点==published証明済み側点、いずれもpublished S5集合とbyte-equal（W6）。単調性によりW上のこれ以外の点はすべてg<0で可視でない。

## computed拡張（W3-W5）

- **W3**: コーナー法則（文法replay完走+コーナー状態+総inc==QF）を完全くさび領域 m_corner<=150 で検証: 78,684点・0失敗（census窓 m<=110 の外側が49,648点。1740z xcheckの完全領域29,036点を含んで拡大）。
- **W4**: エッジレジームを同領域で検証: m_corner-1のX' pre-corner状態（総inc QF+6(m_corner-1)）と m_corner+k（k=1..5）の開放状態（総inc QF+2(m_corner-3)k）: 0失敗。
- **W5**: 疎遠方スライス max m_corner=1000（(d,f)=(2,1) 切片 b<=991・対角(k,k-1,k-2) k<=332・極値5点・合計1,324点）でコーナー+X'+開放ray: 0失敗。

## epistemic precision

本項の定理はg(b,d,f)という純算術対象の分類であり、無条件に証明済み。『可視コーナー』という語の全称解釈には(a) VIS定理（K2310: 可視⟺inc<=20m）と(b) コーナー状態がm_cornerに存在すること（文法完走）が必要で、(b)は本項ではcomputed（W3-W5・有限領域）に留まる。したがって『census可視コーナーはW全体でちょうど14点』の全称版は、K2338-OL完走半分の証明と接続した時点で自動的に成立する（可視性キルは本項で供給済み）。

## 意義

1. **K2338-OL昇格の可視性キル完成**: K2345が次課題として掲げた全称昇格のうち(c)が証明済みになった。残る全称課題は(a)(b)(d)（完走・QF恒等式・エッジレジーム）で、K2344のOL1-OL2機構（MP環・コーナーオラクル）の適用が owner セッションの標的。
2. **単調性killパターンの2例目**: K2344 OL3（V(b,e,f)単調性・2点決定）に続き、『gap関数の座標毎狭義単調減少+有限ボックス』で無限領域の可視点集合が全称決定される事例が2つ目。両者は同型で、オフ格子コーナー定理族の標準的な閉じ方として一般化可能に見える（未主張）。
3. **証拠基盤の131倍→更に拡大**: コーナー法則の有限証拠はpublished 220点→1740z完全領域29,036点→本項78,684点+疎1,324点。census窓の外側（m>110）での系統的失敗なし。

## gradeと次課題

可視性分類: proved（無限くさび上の全称定理）。コーナー法則・エッジレジーム: computed（完全領域 m_corner<=150+疎 max 1000）。次課題はK2338-OL完走半分の全称証明（ownerセッション標的、本項は手を出さない）。

11x11空盤: UNKNOWN。verdicts不消費。check.py/build.py未実行（repo checkoutなし・fast-lane慣例）。
