---
id: K1475
title: "M_6 (Segre 型 d=6 単項曲線) に対する全 quadric 国勢調査 (q=8..128): k(F)=#roots(g)+[a=0]+[e=0]、ケース分解 A-E、λ-補題、条件付き Frobenius カノニック化、q=128 で k>=6 は全て conic (退化 0・max k=10)、q=64 で max k=12・二重直線 63 本、arc 補題 (奇数 h で M_6 は arc: h in {3,5,7} EXACT・一般は CONJECTURE) [PROVEN (補題類は全称) + EXHAUSTIVE q in {8,16,32,64,128}]"
kind: proposition
status: computed
topics: [geometry]
aliases:
- "[PROVEN・全称] k(F,M_6) 計算式: M_6={(t^6,t,1)}+INF+N に対し g(x)=a x^12+b x^7+c x^6+e x^2+f x+g0 とすると k(F,M_6)=#roots(g)+[a==0](INF)+[e==0](N)。deg g<=12 で k<=14、d=4 (k<=10) と違い a=0 の case C/D でも k>=8 が起こり得る。ケース分解: A(a=1,b!=0, b-slice 重み (q-1)/gcd(5,q-1))、B(a=1,b=0, c-slice 重み (q-1)/gcd(6,q-1))、C(a=0,b=1 射影, c-slice {0,1}・c!=0 は重み q-1)、D(a=b=0,c=1)、E(残り、k<=4)。sigma_l: (X,Y,Z)->(l^6 X, l Y, Z) は M_6 を保つ collineation で monic 座標 (b,c,e,f,g0)->(b l^-5, c l^-6, e l^-10, f l^-11, g0 l^-12)、射影 b=1 座標では (c,e,f,g0)->(c l^-1, e l^-5, f l^-6, g0 l^-7)、case D は (e,f,g0)->(e l^-4, f l^-5, g0 l^-6)。"
- "[PROVEN・全称・条件付き] Frobenius (係数平方) は k を保存するが、スライス計数の Frobenius カノニック化 (pair/triple 軌道重み) はスライス固定係数がすべて {0,1} のときのみ有効 (それ以外は軌道がスライス外へ出て count 不変性が壊れる)。有効スライス: case A の b=1、case B/C の c in {0,1}、case D、full census の各 prefix (a,b,c,e in {0,1})。例外スライス (q=16 case A の b=omega^1..omega^4、q=16/64 case B の c=omega^j, j>=1) はフル (e,f) ループで処理して完全性を保持。固定 (e,f) 内の cell 単位の Frobenius 対称性は不成立 (cell 平行は (e,f) も動かす) ので canonical-cell-read 最適化は不可。"
- "[EXHAUSTIVE q in {8,16,32,64}] full 国勢 (全 projective quadric を一度ずつ): q=8 (37,449 個) k-hist {0:9899, 1:13825, 2:9584, 3:2880, 4:1134, 5:126, 9:1}、唯一の k>=6 は conic XY+Z^2 で k=9、M_6 (9 点) と点集合が一致 (q=8 では t^6=t^-1)。q=16 (1,118,481 個) k>=6 {6:809, 7:361, 8:93, 9:15, 11:3}、k=6 typed conic 210 / line pair 596 / double line 3、k>=7 はすべて line pair、max k=11。q=32 (34,636,833 個) k>=6 {6:16368, 7:1023, 8:930} すべて conic で K1469 出版値と完全一致 (校正)。q=64 (1,090,785,345 個) k>=6 {6:530922, 7:145992, 8:59787, 9:639, 10:945, 11:1008, 12:1008}、k=6 typed conic 417186 / line pair 113673 / double line 63、k=9 conic 261 + line pair 378、k=10 line pair 945、k=11 conic 63 + line pair 945、k=12 line pair 1008、max k=12。"
- "[EXHAUSTIVE q=128・family 完全列挙] k>=6 の quadric はすべて conic: {6:17513300, 7:2429637, 8:376047, 9:27940, 10:4445}、line pair / double line は k>=6 に 0 個、max k=10。k>=8 は計 408,432 個、Frobenius 軌道はすべて size 7 (full)。family (軌道重み付き) アルゴリズムの完全性は q=8/16/32/64 での full<->family の per-k・per-type 完全一致と全閉スライスでの軌道展開==重み付き計数で検証。"
- "[EXACT h in {3,5,7} + CONJECTURE 一般] arc 補題: 奇数 h では M_6 のアフィン部分の共線 3 点組は 0 個 (q=8/32/128 で完全列挙)、INF を通る直線はアフィン部分と 1 点、N を通る直線 X=cZ は gcd(6,q-1)=1 点しか切らないので、M_6 は arc。よって奇数 h では line pair は k<=4・double line は k<=2 で k>=6 の退化 quadric は存在し得ず、国勢結果 (q=8/32/128 で退化 k>=6 は 0 個) と整合。偶数 h (q=16/64) ではアフィン共線 3 点組が 35 / 1281 個、N 直線は N+3 点の 4-secant で arc 不成立 (q=64 の二重直線 63 本 = 6 点で M_6 を切る直線)。一般の奇数 h への拡張は CONJECTURE (共線条件 D=t1^6(t2+t3)+t2^6(t3+t1)+t3^6(t1+t2)=0 の対称函数解析が次課題)。"
- "[PROVEN・全称 + CHECK] char 2 quadric 分類判定 (K1472/K1474 と同一): polar 行列は交代で rank 0 <=> double line (F=l^2)、それ以外は根基 nu=(f,c,b) で Q(nu)=a f^2+e c^2+g0 b^2+bcf、Q(nu)!=0 <=> conic (q+1 点・3 点共線なし)、=0 <=> 退化 (零集合は 2q+1 点の直線対または 1 点、k>=2 なら真の直線対)。1 点退化 (横方向 2 次形式の anisotropic ケース) の存在も確認し、verify kit では射影点数え (q+1 / 2q+1 / 1) による独立ルートで分類を検証。tau-ミラー: gcd(6,q-1)=1 のとき k(F,M_6)=k(F∘tau,M_{d'})、d'=6^-1 mod (q-1) (q=8: 6 (M_6 自身)、q=32: 26、q=128: 106)、q=16/64 は gcd=3 で対象外と開示。lambda-不変・ミラーは全 54 例で検証。d=4 の定理 F (XOR-closure) の d=6 への素朴な一般化は 54 例すべてで不成立。"
relations:
- type: extends
  target: K1469
  note: K1469 の d=6 conic k>=6 出版値 (q=8 {9:1}・q=32 {6:16368,7:1023,8:930}) を独立 kit・独立アルゴリズムで完全再現 (S1/V1 で assert)。K1469 が対象外だった d=6 の q=16/64/128 を full/family 完全国勢で埋め、q=128 の Segre 行 (k>=6 全 conic・退化 0・max k=10) を確定した。
- type: extends
  target: K1474
  note: K1474 が残務とした「d=6 (Segre 型) の q=64/128 国勢」を閉じた。K1474 の d=4 手法 (λ-正規化・grid census・char 2 分類・Frobenius 軌道・第二原始多項式 verify) を d=6 に一般化し、d=6 固有の現象 (a=0 でも k>=8、k が 12 まで、退化 quadric の h 偶奇依存、1 点退化 quadric) を追加で確定。K1474 の b 正規化が d=4 固有 (cube map) だったのに対し、d=6 は b-slice gcd(5,q-1) と c-slice gcd(6,q-1) の剰余類構造で処理。
- type: extends
  target: K1472
  note: char 2 分類判定 (polar 根基・Q(nu)) を d=6 国勢で再利用し、退化 quadric の幾何 (2q+1 点直線対・1 点退化) を明示化。定理 F の XOR-closure が d=6 で成立しないことを例示し、d=4 固有の構造である可能性を記録。
artifacts:
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/PROOF.md
  role: proof
  note: 計算式・ケース分解・λ-補題・Frobenius 条件付き有効性 (無条件適用バグの修正開示)・grid/tally アルゴリズム・閾値・分類判定 (1 点退化の char 2 特殊性)・τ-ミラー・国勢結果表・arc 補題・開発バグ 6 件の開示
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/probe_k1475.py
  role: verification
  note: 主実装 (S1..S5 セクション、第一原始多項式、grid (c,g0)、identity・K1469 校正・軌道展開・ミラー・λ の全 assert)
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/verify_k1475.py
  role: verification
  note: 独立検証 (第二原始多項式、転置 grid (g0,c)、単一パス hist、(f 外側, e 内側)・逆順 x ループ、射影点数えによる分類サンプル検証)。V1..V5 全 PASS
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/arc_test.py
  role: verification
  note: M_6 アフィン共線 3 点組の完全列挙 (奇数 h で 0 個を assert、偶数 h の計数を出力)
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/fresh_run.sh
  role: verification
  note: probe・verify の 2 走と全出力の byte 比較。FRESH_RUN_OK (2 パス byte 同一、3m16s)
- path: research/experiments/ag2q-segre-d6-conic-census-monomial-20261130/out/probe_k1475.json
  role: data
  note: 最終成果 (全 q の国勢・軌道統計・54 例の roots/mirror/lambda 検証つき)

## 命題

---
M_6 (Segre 型 d=6 単項曲線) に対するすべての射影 quadric の
k(F,M_6) 完全国勢調査。q=8/16/32/64 は全 quadric を一度ずつ数える
full census、q=128 はケース分解と lambda/Frobenius 軌道重みによる
family census (完全列挙)。k>=6 は型別 (conic / line pair /
double line) に分類。補題類 (計算式・ケース分解・lambda-不変性・
Frobenius カノニック化の適用条件・tau-ミラー) は全称。

## 対象範囲

有限: q in {8,16,32,64,128}。補題は全称だが数表はこの範囲のみ。

## 根拠

- K1469 較正: d=6 conic k>=6 について q=8 {9:1}・q=32
  {6:16368,7:1023,8:930} を独立 kit・独立アルゴリズムで完全再現。
- full<->family 恒等: q=8/16/32/64 で per-k ヒストグラムと
  per-type (k>=6) 表が完全一致 (毎回 assert)。
- 軌道展開検証: すべての Frobenius 閉スライスで k>=8 解の軌道展開が
  lambda 重み付き計数と厳密一致。
- 独立検証 verify_k1475: 第二原始多項式・転置 grid・単一パス hist・
  ループ順変更・射影点数え分類。V1..V5 全 PASS。
- 再現性: probe・verify とも 2 走 byte 同一 (FRESH_RUN_OK)。

## 限界 (過大主張の排除)

- q=128 の family 手法の正しさは q<=64 での full 恒等と軌道展開による
  間接検証 (q=128 の full census は約 4e12 評価で未実施)。
- XOR-closure 不成立は 54 例での観察 (反例による全称の否定は
  していない; 特定族への言及もしていない)。
- 奇数 h の arc 主張は本項では h in {3,5,7} の EXACT 検証と
  CONJECTURE だったが、その後 K1476 により全称証明された。
- 11×11 空盤 (19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class) は全時点 UNKNOWN のまま (verdict 不消費)。
