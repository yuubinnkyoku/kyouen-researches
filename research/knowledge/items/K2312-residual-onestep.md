---
id: K2312
title: "FINDING（残りcensusの最初の族化）: 4ブロック残り12,980状態のダンプに無限パラメータラインが含まれる——1ステップライン X(m)={-1}∪[1,m-1]∪[m+1,4m-1]∪{4m+1}（m≥2）はW(m)への単一出版ステップ(0,1)の像（x=0→-1, y=4m→4m+1）で、inc=8m+2、8m+2≤20mが全m≥1で成立するため**ライン全体がcap-20mで可視（全称）**、[1,110]では109/12,980（m=2..110の全m）、全10出版族のどの族テンプレートにも解なし（K2310 part-E solver scanが証明、構造的不両立: WのB2は単点・V/RS/LD/G~の最終ブロックは4m終端・XRのB2は[-1,r-1]開始・HDのB2は単点・L/T/Gは3ブロックor 4m終端）——残りcensusは一過性状態の寄せ集めではなく無限パラメータラインを含む; 次の族化ターゲットとして{4m+1}終端1,645状態・{-1}開始437状態の2アンカークラスと残りsurvey（単点ブロック数分布{0:2565, 1:7097, 2:3274, 3:41, 4:1}、inc/20m中央値0.822）を提示"
kind: finding
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, residual-census, family-ization, one-step-line, census-reachability, closed-form-visibility, residual-survey]
aliases: [one-step-line, residual-onestep, x-of-m-line, first-residual-family]
relations:
  - type: extends
    target: K2310
    note: "K2310が宣言した次ステップ「12,980個の4ブロック残りリスト（次の族化ターゲットの直接入力）」の最初の族化インスタンスを提供: 残りリストの最初のper-m例が示したパターンを解析し、X(m)={-1}∪[1,m-1]∪[m+1,4m-1]∪{4m+1}（m≥2）が単一出版ステップ(0,1)の像であることを特定。Q1（記号、全m≥2一斉）: 出版sym_applyをアフィン端点上でそのまま実行し、衝突なし（0≠4m, 0≠4m+2）・ブロック[1,m-1]と[m+1,4m-1]が非空（m≥2）・マージなし（0と4mのギャップ）・出力==X(m)を全比較確定で証明、ステップinc=8m+2≥4。Q2: Faulhaber恒等式 norm(X)-norm(W)==8m+2==ステップinc。Q3: 8m+2≤20m⟺m≥1/6→**ライン全体が可視（全称）**。Q4: m∈[2,110]の109回の独立BFS実行でcensus所属を確認。Q5: 109メンバー全てがK2310出版ダンプに存在（109/12,980、m=2..110の全m）——part-E solver scanが「どの族テンプレートにも解なし」を証明済みなので、1ステップラインは全10出版族の外にある（READMEに族ごとの構造的不両立の議論も記録）。Q6: 次の族化パス用の残りsurvey（単点ブロック数分布、{4m+1}終端1,645、{-1}開始437、両アンカー109、最終ブロック4m終端9,713、inc/20m∈[0.250,1.000]中央値0.822）。"
  - type: related
    target: K2311
    note: "1ステップラインは(4m+1)アンカーをXR/HDと共有するが、B2=[1,m-1]（区間）がXRのB2=[-1,r-1]ともHD k=1のB2={1}（単点）とも異なる。K2311のk=1ラインと同様に、出版族のドメイン外のパラメータラインがcensusに無限に含まれる例だが、X(m)は1ステップで到達可能という点で更に単純。"
  - type: related
    target: K2303
    note: "K2310の残りcensus構造（ブロック数別: 2/159, 3/2,529, 4/12,980, 5/8,863, 6/784, 7/1）のうち4ブロックの最初の族化。3ブロック・5ブロックの残りリストと{4m+1}終端1,645状態・{-1}開始437状態のアンカークラスが次のターゲット。"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-onestep-0452z-20261214/scripts/one_step_line.py
    role: verifier
    note: "1ステップライン検証キット（Q1-Q6、224チェック、2回実行byte-identical、1秒未満）。Q1: 出版sym_applyのアフィン端点上での逐語ミラー（記号、全m≥2）。Q2: Faulhaber inc恒等式。Q3: 可視性の全称判定。Q4: 109回の独立BFS。Q5: K2310出版ダンプとのクロスチェック（兄弟キットのログJSONを相対パスで読む、無ければskip+note）。Q6: 残りsurvey。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-onestep-0452z-20261214/scripts/q20_extract.py
    role: verifier
    note: "出版pin（sha256 de8329e2...、K2306 XRキットMANIFESTとbyte-exact）。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-onestep-0452z-20261214/output/one-step-line-log.json
    role: log
    note: "機械ログ（survey計数を含む）。2回実行byte-identical。"
  - path: research/experiments/parabola-ddim-moment-curve-s0-residual-onestep-0452z-20261214/README.md
    role: manifest
    note: "キットREADME（FINDING陈述・族ごとの構造的不両立・機械チェック・survey・再現手順・認識状態）。MANIFEST-sha256同梱。"
