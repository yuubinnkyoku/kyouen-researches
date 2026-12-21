---
id: K2475
title: "D4dH変種の全称同定 (D4DH-ISOM): Hadamard変換 T=H/2（D4D-ALLM kitの(b,t)座標変換 2T(x)=Hx そのもの）は直交involutionで、T(𝟙/m)=(2/m)e₁・T(0,1,−1,0)=(0,1,−1,0)・T(0,0,1,−1)=(0,0,1,−1)・T(0,0,0,2)=(1,−1,−1,1)∈D4d_m・逆にT((2/m)e₁)=𝟙/m・T(1,−1,0,0)=(0,0,1,1)∈D4dH_m。生成素の移送係数はm非依存の整数（m依存は係数1の対 𝟙/m↔(2/m)e₁ のみ）ゆえ T(D4dH_m)=D4d_m が格子として全m≥2で成立。D4dH_m=(D4∩{x₁=0})+Z·𝟙/m（HNF基底の後半3行のZ-span={x∈Z⁴: x₁=0, x₂+x₃+x₄偶}・明示公式b=x₂,c=x₁+x₂,d=(x₂+x₃+x₄)/2）。よってD4d_mで証明済みの全定理（rel=8/26・f-vector・rho²・Voronoi/Delaunay構造・真射影on-set K2471/K2472/K2474・パリティ定理K2427）はD4dH_mにそのまま移送され、D4D-ALLM kitの5値HERMITE_XCHECK census一致（m∈{2,4,8,3,9}のf-vector・rel・minNorm²・detGram全一致）が全称的に説明される。15 checks failures=0・3回byte-identical・27m値（奇偶両側）で相互検証"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4DH-ISOM, D4DH-HADAMARD-ISOMETRY, D4DH-STRUCTURE-CHARACTERIZATION]
relations:
  - {type: proves, target: K2423, note: "次課題(e)『(b,t)座標の偶数m側・D4dH変種（D4D-ALLMのcensusにあり）への適用』を決着。偶数m側はK2427 Part E（relint on-set 2^(4−d)）+K2474（真射影on-set・foot==barycenter∈relint）で決着済み。D4dH側は本itemで決着: (b,t)座標変換 T=H/2 をD4dH_mに適用するとちょうど主族 D4d_m が得られる（T(D4dH_m)=D4d_m・全m）。「適用」という課題文言の最も強い意味（変換が族の同値を実現する）で解決"}
  - {type: proves, target: K2427, note: "次課題(c)『D4dH変種（K2466のcensusにあり）への(b,t)座標適用（K2423(e)継承）』を決着。T=H/2の格子同値により、K2427で証明した全偶数m構造（rel=8・f=(16,32,24,8)・頂点on-set=16 cell corners・relint spectrum {1,2,4,8,16}・64 splits恒等零・パリティ定理）とK2427 Part Oの奇数m構造（rel=26・0 splits）がD4dH_mに移送される"}
  - {type: verifies, target: K2466, note: "D4D-ALLM kitのHERMITE_XCHECK（m∈{2,4,8,3,9}）でD4dH_m と D4d_m のcensusが全項目一致（f-vector・rel・minNorm²・detGram）していた観測を、全称格子同値 T(D4dH_m)=D4d_m の帰結として説明。本kitはdetGram（4/m²・27値）とminNorm²（4/m²・27値・窓列挙）を正確計算し出版5値と一致を確認"}
  - {type: related, target: K2474, note: "K2474（偶数m真射影on-set）・K2471/K2472（奇数m真射影on-set）の全定理が、T=H/2の格子同値によりD4dH_m側でもそのまま成立（移送）。D4d族のVoronoi/Delaunay微細構造は主族・HNF族の双方で全称確定"}
artifacts:
  - {path: research/experiments/d4dh-isom-2306z-20261215/scripts/d4dh_isom.js, role: verifier, note: "D4dH同値検証kit（純JS・依存なし・決定論的・BigInt Frac・float不使用）。E1直交involution・E2/E3生成素相互移送108/108（Cramer正確解・27m値）・E4閉形式画像恒等式・E5HNF構成整合（明示的整数係数証明書・相互包含）・E6構造同定（D4∩{x₁=0}+Z𝟙/m・7³窓）・E7計量スポットチェック（detGram==4/m²・minNorm²==4/m²・出版5値一致）。15 checks failures=0・3回byte-identical・約0.6秒"}
  - {path: research/experiments/d4dh-isom-2306z-20261215/output/log.json, role: data, note: "正本（892 bytes・3回byte-identical・sha256 6919645d…）"}
  - {path: research/experiments/d4dh-isom-2306z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 79bbb785…・stderrは環境由来node警告のみ）"}
  - {path: research/experiments/d4dh-isom-2306z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4dH変種の全称同定 (D4DH-ISOM)

## 命題

D4dH_m（superlatDef("D4", m, [[1,2,1,2]])・HNF基底
[[1,1,1,1],[0,m,−m,0],[0,0,m,−m],[0,0,0,2m]]・D=m、ambient は行をmで割る）
について、Hadamard変換 T = H/2（H は4次正規Hadamard・D4D-ALLM kitの
(b,t)座標変換 2T(x)=Hx）は

**T(D4dH_m) = D4d_m（格子としての等式・全m≥2）**

を満たす。ただし D4d_m = Z-span{(2/m)e₁, (1,−1,0,0), (0,1,−1,0), (0,0,1,−1)}
= A₃ + Z(2/m)e₁（主族・T座標基底）。

## 証明（3行）

1. T は直交 involution: H·Hᵀ = 4I ゆえ T=H/2 は直交行列・T²=I。
2. 生成素の相互移送: D4dH_m = Z-span{𝟙/m, (0,1,−1,0), (0,0,1,−1), (0,0,0,2)}
   の4生成素のT-像はすべてD4d_mの整数結合
   （T(𝟙/m)=(2/m)e₁・T(0,1,−1,0)=(0,1,−1,0)・T(0,0,1,−1)=(0,0,1,−1)・
   T(0,0,0,2)=(1,−1,−1,1)=(1,−1,0,0)−(0,0,1,−1)）。逆も同様
   （T((2/m)e₁)=𝟙/m・T(1,−1,0,0)=(0,0,1,1)=(0,0,1,−1)+(0,0,0,2)）。
   係数はすべてm非依存の整数（mに依存するのは係数1の対 𝟙/m↔(2/m)e₁）。
3. T(D4dH_m) ⊆ D4d_m と T(D4d_m) ⊆ D4dH_m（T involution）から
   T(D4dH_m) = D4d_m。直交写像は距離・内積・Voronoi/Delaunay構造の全てを保つ。

## 構造的同定

**D4dH_m = (D4 ∩ {x₁=0}) + Z·𝟙/m**: HNF基底の後半3行のZ-spanは
{x ∈ Z⁴: x₁=0, x₂+x₃+x₄ 偶} = D4 ∩ {x₁=0} と一致（明示公式
b=x₂, c=x₁+x₂, d=(x₂+x₃+x₄)/2 で任意の元を再構成）。D4dH_m は
「D4をe₁方向に切った3次元格子 + 𝟙/m方向の1次格子」であり、
主族 D4d_m = A₃ + Z(2/m)e₁ のHadamard対偶的な実現。

## 帰結

- D4d_m の全定理（K2423 rel=26・K2427 偶数構造+パリティ定理・K2469 面構造・
  K2471/K2472/K2474 真射影on-set）はD4dH_mに移送されて全称成立。
- D4D-ALLM kitの5値HERMITE_XCHECK census一致（f-vector・rel・minNorm²・
  detGram）はこの全称同値の帰結として説明される。
- detGram(D4dH_m) = detGram(D4d_m) = 4/m²・minNorm² = 4/m²（全m≥2・
  minは±𝟙/mで達成・窓列挙で27値検証・窓の正当化はCauchy-Schwarz）。

## 検証

kit（d4dh_isom.js）: E1 直交性・involution・等距（一般点）・E2/E3 生成素
相互移送（27m値×4生成素=108/108・Cramer正確解+検証）・E4 閉形式画像の
恒等式・E5 HNF構成との整合（明示的整数係数証明書・両方向・27値）・
E6 構造同定（7³窓・明示公式）・E7 計量スポットチェック（detGram・minNorm²・
出版5値一致）。**15 checks failures=0・3回実行byte-identical**（stdout・log.json）。

## エピステミックな位置づけ

- 全称性の根拠はm非依存の整数/有理恒等式（係数1の対 𝟙/m↔(2/m)e₁ を除き
  すべてmに触れない）。27値検証は独立有限相互検証。K2471/K2472/K2474と
  同じ構造。
- f-vector・rel・rho²等のcensus量は再計算せず移送で確定（計量の
  スポットチェックのみ実施）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.pyは統合時に
  実行（本セッションはPC到達不可のため未実行）。
