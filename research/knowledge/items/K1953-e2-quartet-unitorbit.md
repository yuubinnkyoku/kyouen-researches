---
id: K1953
title: "E2 quartet構造定理（構成方向・全称証明）+ 単位軌道無限族 + プルバックquartet: quartet条件 Q: a₁d₂²−9b₁n₂²=72（簡約τ=−n/d、aᵢ=dᵢ²−9nᵢ²・bᵢ=dᵢ²−nᵢ²、K1952マスター恒等式18p₁q₁p₂q₂−s₁²s₂²=9G₁²とは G₂²·Q値=72 の双方向純代数で同値）の下で衝突点は双線形積 P₁=(−d₁d₂/3, d₁n₂)・P₂=(−d₁d₂/3, n₁d₂)、pos像 R₁=(n₁n₂,−n₁d₂)・R₂=(n₁n₂,−d₁n₂) に決定、共有h₁恒等式（無条件）・等span・5格子点円 (0,0),(1,h₁),(2,h₂),(3,r₁),(3,r₂) が**族解・非族解を区別なく全quartetで証明**されK1952オープン課題「span equality for non-family solutions (Q1/Q2 machine-verified only)」が閉じる + 積分性補題（L1: Q mod 3⟹3|d₁d₂、L2: Q mod 8⟹OO型≥1でh₁整数、EO+EO/EO+OE/OE+OEは即死）+ 定理C: Q1/Q2中心の単位軌道無限族（partner方程式X²−DY²=72a₁、gcd(d₃,n₃)∈{1,3}でg=3⟺9|Y_k、mod 9軌道の純周期性から1周期走査でY_k≢0 (mod 9)⟹全kでgcd=1、K1952予想「各pair-2が無限解族を持つ」を非族中心2つで証明、k=1のshared spanは73桁/127桁）+ プルバックquartet: 未説明だったpos-pos衝突w=8953896はΦ⁻¹プルバック neg(548,325)×neg(221425,141121) のQ=72 quartetのpos像でsame-w min行衝突6組すべて説明完了 + K1952の独立第二実装クロスチェック（7ヒット走査・Pell(10)族閉形式・box外予測k=5/k=6 span 128900318/4894817618 厳密一致）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, pell-equation, quadratic-field, monomial-map, phi-pair, mod-3-structure, mod-8-structure, census, infinite-family, unit-orbit, pullback]
aliases: [quartet structure theorem, quartet condition Q, shared-h1 identity, five-point circle, unit orbit quartet family, pullback quartet, mod-9 orbit proof, K1952 cross-check]
relations:
- type: extends
  target: K1952
  note: 並走出版のマスター恒等式キット（commit 346064e1）の3つのオープン課題を進める。(1)「span equality for non-family solutions (Q1/Q2 machine-verified only)」→ 定理A構成方向の全称証明で閉じる（共有h₁恒等式・等span・5点円はQの下で任意のquartetに成立、族・非族を区別しない）。(2)「master identity origin / 各pair-2が無限解族を持つという予想」→ 定理Cが非族中心neg(53,41)/neg(65,41)で証明（単位軌道+mod 9軌道証明）。(3) 彼らの7ヒット走査・Pell(10)族・box外予測n=5/n=6の独立第二実装クロスチェック（全て厳密一致、k=6 span 4894817618含む）。座標変換: マスター恒等式 ⟺ G₂²·(a₁d₂²−9b₁n₂²)=72（双方向純代数、pair-2がG=1の順序でQそのもの）
- type: related
  target: K1948
  note: 元の次回課題①「quartet恒等式の導入証明」はK1952が閉じた。本項目はその簡約(n,d)座標版を構成方向で全称化し、TAU積表の双線形積w=−den(τ₁)num(τ(B₂))等が4つのon-branch条件の単一二次条件Qへの帰着であることを独立に確認
- type: related
  target: K1950
  note: Φパラメータ作用をプルバック・族予測に使用。pos側quartet点はΦ像分岐上の単項写像像で、τ(Bᵢ)=−1/(3τ(Aᵢ))が約分不変性から全称確認
- type: related
  target: K1951
  note: 点レベル構造（点整除法則a(w²+1)=b(r²+9)）に対するペアレベル構造。mod 8型判定補題L2はp≡3 (mod 4)障害軸と並ぶペアレベルパリティ障害
- type: related
  target: K1947
  note: 110分岐表（sha256 e9935149）を検証データに使用。same-w min行グループ6組すべてがquartetで説明完了（K1952は5組まで、pos-pos衝突w=8953896が本項目で説明）。110 min行中20行がquartet点（Q1:4・Q2:4・退化:2・族:8・プルバックpos:2、neg(1,1)行はr-flip、S6b機械カウント）
- type: related
  target: K1946
  note: sweep出版単数（neg(53,41)場D=4,096,105・neg(65,41)場D=4,032,145）を再検証（u²−Dv²=1）して定理Cの単位軌道に使用
artifacts:
- path: research/experiments/e2-quartet-unitorbit-20261209/scripts/quartet_derive.js
  role: verifier
  note: S0-S6b（provenance FNV・τ再計算・Q1/Q2/QD全検証・Pell(10)族k=0..6・1176ペア走査=K1952 S6第二実装・単位軌道k=1..3・mod 9軌道証明・プルバックquartet・same-w 6グループ+S6b quartet点min行20行カウント）。1003チェック・TOTAL_BAD=0・2回実行byte-identical・決定論的
- path: research/experiments/e2-quartet-unitorbit-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本（K1949/K1950/K1951/K1952キットと同一bytes・sha256 e9935149・FNV-1a64 aec548e3ef2e41a9）
- path: research/experiments/e2-quartet-unitorbit-20261209/output/quartet_derive.log
  role: log
- path: research/experiments/e2-quartet-unitorbit-20261209/README.md
  role: derivation-record
  note: 定理A（構成方向の全称証明・共有h₁恒等式・5点円・等span）・補題L1/L2（mod 3/8）・定理B（Pell(10)族=K1952 S7第二実装）・定理C（単位軌道族+mod 9軌道証明）・プルバックquartetの導出記録と、K1952マスター恒等式との座標変換（G₂²·Q値=72）
---

# E2 quartet構造定理・単位軌道族・プルバック（K1953）

K1952（並走セッション、commit 346064e1）がquartetマスター恒等式・τパラメータ公式・Pell(10)族定理・7ヒット完全走査を先に出版した。本項目は重複を再出版せず、(i) 構成方向の全称証明（K1952オープン課題「span equality」を閉じる）、(ii) 積分性補題L1/L2、(iii) 非族中心の単位軌道無限族（K1952予想を2中心で証明）、(iv) プルバックquartet（6番目のsame-w衝突を説明）、(v) K1952の独立第二実装クロスチェック、を出版する。

## 記号

neg(p,q): g=gcd(|p−q|,p+q)、簡約 (n,d)=(|p−q|,p+q)/g（gcd(n,d)=1、d>3n≥0）、τ=−n/d、**a=d²−9n²、b=d²−n²**（分岐方程式 a w²−b r²=8d²）。pos(p,q)はK1948/K1950と同じraw三つ組。Φはneg(p,q)→pos((2p−q)/g',(2q−p)/g')。単項写像: neg点(w,r)→pos点(|τ|r, 3|τ|w)。D(h₁,h₂,r)=0はK1943の4点共円行列式。

**K1952との座標変換**: sᵢ=pᵢ+qᵢ, tᵢ=pᵢ−qᵢ, Gᵢ=gcd(sᵢ,tᵢ)に対しdᵢ=sᵢ/Gᵢ, nᵢ=tᵢ/Gᵢと置くと、マスター恒等式18p₁q₁p₂q₂−s₁²s₂²=9G₁² ⟺ **G₂²·(a₁d₂²−9b₁n₂²)=72**（pᵢqᵢ=Gᵢ²bᵢ/4・a₁d₂²−9b₁n₂²=9b₁b₂−8d₁²d₂²の双方向純代数）。pair-2がG=1の順序ではマスター恒等式 ⟺ Q。原始neg分岐ではG∈{1,2}（G=2⟺p,q両奇、G=1⟺逆パリティ）で、7ヒットはすべて一方G=2・他方G=1。

## 定理A（quartet構造、構成方向: 全称証明）【K1952オープン課題(2)を閉じる】

**定理**: neg分岐対A₁,A₂（簡約(n₁,d₁),(n₂,d₂)）が **Q: a₁d₂²−9b₁n₂²=72** を満たすなら:

1. P₁=(−d₁d₂/3, d₁n₂)∈A₁、P₂=(−d₁d₂/3, n₁d₂)∈A₂（同一w。on-branchは Q=72 と代入比例式 a₁w²−b₁r₁²=(d₁²/9)Q で同値）
2. 再構成h₁=(rᵢ+w+tᵢ)/2（tᵢ=τᵢ(rᵢ+3w)=nᵢ(dⱼ−nⱼ)∈ℤ_{≥0}）が両点で**同一整数**を与える（共有h₁恒等式は無条件の代数恒等式、h₂=h₁−w）
3. D(h₁,h₂,r₁)=D(h₁,h₂,r₂)=0: 円は**5格子点** (0,0),(1,h₁),(2,h₂),(3,r₁),(3,r₂) を含む
4. span(P₁)=span(P₂)=h₂−min(0,h₁)（h₂>max(h₁,r₁,r₂)はd₂>3n₂等から恒常的）。**族解・非族解（Q1/Q2）を区別なく全quartetで成立** — K1952ではQ1/Q2のspan一致はmachine-verified onlyだった
5. 単項像 R₁=(n₁n₂,−n₁d₂)∈Φ(A₁)、R₂=(n₁n₂,−d₁n₂)∈Φ(A₂)（同一w'=n₁n₂、交叉span |r(R₁)|=r(P₂), |r(R₂)|=r(P₁)、τ(Φ(Aᵢ))=−1/(3τ(Aᵢ))）

**積分性補題**: (L1) Q mod 3 ⟹ d₁²d₂²≡0 (mod 3) ⟹ 3|d₁d₂（w整数。K1952 S6bのside条件3|s₂に対応）。(L2)【新】Q mod 8: 原始分岐の型OO（n,d両奇⟺p,q逆パリティ）はa≡b≡0 (mod 8)、EO/OEはa,b奇で、EO+EO・EO+OE・OE+OE型ペアはQ∈{1,3,5,7} (mod 8)≠0で即死。**Q=72 ⟹ OO型≥1** ⟹ h₁整数。

**必要性方向**: 観測6衝突と新発見4族・単位軌道实例の全構成点が観測値と厳密一致することで有限検証済み（r-flip等の既知対称性を除く一意性は今後課題）。

## 定理B（neg(5,4)×Pell(10)無限族）【K1952 S7と同内容・独立第二実装】

Q(neg(5,4),A) ⟺ 簡約(n,d)がd²−10n²=1（K1952のs²−10t²=4はs=2d,t=2n）。族分岐neg(d+n,d−n)、漸化式x_{k+1}=38x_k−x_{k−1}、閉形式w=−3d, r₁=9n, r₂=d, h₁=4n−d, h₂=4n+2d, span=2(d+2n)=3p−q。k=0..4はcensus内（min行=quartet点、8行一致）。**k=5,6はK1952出版予測と厳密一致**: neg(51965329,26995669) span 128900318、neg(1973314045,1025124517) span 4894817618（スクリプト明示チェック）。

## 定理C（単位軌道族: 全称証明）【K1952予想を非族中心で証明】

中心A₁のpartner方程式はX²−DY²=72a₁（X=a₁d₂,Y=3n₂,D=a₁b₁）と同値で、単数u²−Dv²=1の軌道(X,Y)→(Xu+YvD,Xv+Yu)が解を保存する。各kでa₁|X_k・3|Y_k（帰納）・X_k,Y_k奇（u奇v偶D奇）・d₃>3n₃・gcd(d₃,n₃)∈{1,3}（g²|72と奇性）で、3|d₃はQ mod 3から必然なのでg=3⟺9|Y_k。(X_k,Y_k) mod 9の軌道はdet=1行列で純周期的であり、1周期の機械走査でY_k≢0 (mod 9)（Q1: 周期2、Q2: 周期1）⟹ **全kでgcd=1**、neg(p₃,q₃)は原始分岐でA₁とquartetをなす。**族は無限**（Q1: D=4,096,105、Q2: D=4,032,145。k=1のshared spanは73桁・127桁、k=1..3機械検証）。

## プルバックquartet【新: same-w衝突6組すべて説明完了】

**pos-pos衝突w=8953896**（pos(257,34)×pos(301729,60817)、K1952では未説明）はΦ⁻¹プルバックquartet **neg(548,325)×neg(221425,141121)**（Q=72）のpos像。neg衝突点w=−52750443 span=59636561はbox外で、両neg分岐がcensusにない理由を同時に説明。pos構成点は2行のcensus min行と厳密一致。**K1947センサスのsame-w min行衝突6組（w=−3,−812301,−1321767,96582,225492,8953896）すべてがquartetで説明完了**。

## 有限結果（機械検証・census完備範囲）

- **1176ペア走査**（K1952 S6完全走査の独立第二実装）: census 49 neg分岐の全ペアでQ成立は**ちょうど7組**、K1952の7ヒットと同一。
- **110行中20行がquartet点**（機械カウント: Q1:4・Q2:4・退化:2・族:8・プルバックpos:2、neg(1,1)行はr-flip）。
- **単位軌道k=1..3**: 両中心ともgcd=1・全quartet検証成功（span 73/140/207桁・127/254/381桁）。

## 限界

- 必要性方向（衝突⟹Q）の一般一意性は未証明（有限検証のみ）。Q走査はcensus 49分岐に限定され、census外neg分岐を含むquartetの系統的列挙は今後課題（プルバック型はpos像がbox内でもneg分岐がbox外になりうることを実例で示した）。
- 定理Cは観測された2つの非族中心についての証明で、任意中心での無限族存在は一般未証明（partner方程式の可解性が障害）。
- min-span行=quartet点の一般則は未証明（族k=1..6で確認・予測）。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。
