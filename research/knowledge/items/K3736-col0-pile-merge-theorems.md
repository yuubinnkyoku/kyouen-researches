---
id: K3736
title: "パイル併合定理 C/C*: 飽和領域 (z>=R) での完全形状崩壊 — パイル数・パイル構成によらず H(R,X,z) = H(R,(S,),z+1) = 2·[R奇] (R<S+[S奇]) / S mod 2 (それ以外)。2パイル版 C・万能版 C*・uniformity U (R<=z+1)・frontier class W (b>=delta)・strict-zone 転写 T (R<=z+2j+1, K3733 j>=1 step との共同) はいずれも選択肢集合一致型 R 帰納で pinned engine セマンティクス内証明済み。K3734 定理 D の w<=0 枝 (補題 SAT) と K3734 定理 E 飽和枝は独立導出で一致 (相互検証)。ライン族 (m,b,1^j) の深部行 m+b+2j<=t の全 j 値プロファイルが閉形式化"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [pile-merger theorem, universal shape collapse, saturated region merger, col-0 identification, frontier class theorem]
relations:
- type: proves-value-level-transfer-strict-zone
  target: K3732
  note: "次課題「反対角線転写の証明」の値レベル strict zone (m+b<=t+1, 全 j) が定理 T として成立 (K3733+K3734-系G ルートとは独立の第 2 ルート)。さらに深部行 m+b+2j<=t の値プロファイルを完全閉形式化 (z0 全 b 公式の S<=t 部分を含む)"
- type: independent-cross-validation
  target: K3734
  note: "定理 D の w<=0 飽和枝 = 本項の補題 SAT (手続きの異なる独立導出で一致)。定理 E の飽和枝 = C* の (n,1) 特殊例 (解析的同一性、28,080 セル engine==CxD==E 三者一致)。C* はこれを全パイル形状 (1 パイル尾・任意パイル数) に一般化"
- type: joint-with
  target: K3733
  note: "定理 T の j>=1 ステップは K3733 の構造定理 (j>=1 無条件) をそのまま使用。j=0 ゲートは本項の定理 C で s=a が保証され閉じる。K3733-DELTA の 1,753,488 セル経験則の定理化 (第 2 独立ルート)"
- type: consistent-with
  target: K3716
  note: "T1/Psi ライン族閉形式 (S_c master theorem の系) と C-FORM は S<=t 帯で同一の値を与える (境界セルで値が一致する形で整合)"
- type: promotes
  target: K3728, K3731
  note: "参照行 (k-1,1) の値は本項では C* の一特殊例。K3728/K3731 の閉形式は特定レンズ族の記述であり、C* は全レンズの飽和領域を一括して定義する"
- type: independent-cross-validation
  target: K3735
  note: "定理 F (3パイル (n,1,1) 完全マップ、並走レーン c58db5d7) の (B) w<=0 枝 F=2[R奇] (R<B(n)) / [n奇] (R>=B(n)), B(n)=n+2+[n奇] は、C* の (n,1,1) 特殊例 (S=n+2: 2[R奇] (R<S+[S奇]) / S mod 2) と解析的に一致 (S+[S奇]=B(n), S mod 2=[n奇])。飽和有限ケース検証+automaton 恒等式 (K3735) と選択肢集合一致 R 帰納 (本項) という独立手法で同一の飽和則に到達した第 3 の相互検証。C* は全形状の飽和領域を一括決定、K3735 は (n,1,1) の全対角 (w>=5 プラトー含む) を決定 — 補完関係"
artifacts:
- path: research/experiments/cm7-col0merge-0115z-20261229/verify_col0_merge.py
  role: verifier
  note: "C-THM (182,520) / C-FORM (182,520) / E-CONS (28,080 三者一致) / U-THM (26,544) / W-THM (5,236) / TRANS (780,450) / C-FAIL (失敗地図+predC 健全性 0 違反) / DEVIATE (一致の census) / C3-PROBE (50,575) 全 BAD=0"
- path: research/experiments/cm7-col0merge-0115z-20261229/cstar.py
  role: verifier
  note: "C* 万能併合 (全分割形状 S<=12, 89,355 セル engine==merge==sat BAD=0) + 補題 SAT (3,744 セル)"
- path: research/experiments/cm7-col0merge-0115z-20261229/c4_probe.py
  role: data
  note: "4 パイル併合 24,375 セル・(m,b,1) 併合 4,235 セル (C* のスパン確認)"
- path: research/experiments/cm7-col0merge-0115z-20261229/cfail_map.py
  role: data
  note: "C 失敗地図の (dw,t) 分解 (z 閾値族の表)"
- path: research/experiments/cm7-col0merge-0115z-20261229/dev_coinc.py
  role: data
  note: "frontier 偏差の一致セル census (delta=2, R 偶の構造)"
- path: research/experiments/cm7-col0merge-0115z-20261229/u_extend.py
  role: data
  note: "delta=2 R 偶の uniformity 拡張の反例特定 (S=R-1 の 13 セル)"
- path: research/experiments/cm7-col0merge-0115z-20261229/wstable.py
  role: data
  note: "遠方安定化の形状崩壊の反証 (R-z>=S で値=S mod 2 は一般形状で偽)"
- path: research/experiments/cm7-col0merge-0115z-20261229/NOTES.md
  role: notes
  note: "定理の正確な陳述・証明構造・重複切り分け・エピステミック定型"
- path: research/experiments/cm7-col0merge-0115z-20261229/MANIFEST-sha256
  role: manifest
date: 2026-12-29
scope: "pinned engine model 447f639d セマンティクス内: H(R,X,z) (X は任意のパイル分割、z>=0, R>=0)。定理は全称 (証明付き)、失敗地図・一致構造は有限窓の経験的観測。11×11 空盤は管轄外"
evidence: "証明 (選択肢集合一致型 R 帰納、手書き) + 機械検証アンカー: C-THM 182,520 / C* 89,355 (全分割形状) / C-FORM 182,520 / U-THM 26,544 / W-THM 5,236 / TRANS 780,450 / E-CONS 28,080 / SAT 3,744 / C3+C4+J1 79,185 セル、全 BAD=0。認証述語 predC (ゲート鎖) の健全性 0 違反。engine pin 447f639d"
---

# K3736: パイル併合定理 C/C* と飽和領域の完全形状崩壊

engine pin 447f639d。対象は生再帰 H(R,X,z) (X: 任意のパイル分割)。
K3732 の次課題「反対角線転写の証明」から出発し、K3733 (転写ゲート)・
K3734 (単一パイル/(n,1) 完全閉形式) との重複を切り分けた結果、
「参照行 (b=1) への転写」ではなく「**単一パイルへの併合**」という
直交方向が丸ごと空いていることを見出した。

## 定理 (全て pinned engine セマンティクス内で証明付き)

**補題 SAT (飽和単一パイル)**: z >= R で
H(R,(n,),z) = 2·[R 奇] (R < n+[n 奇]) / n mod 2 (R >= n+[n 奇])。
値は z 非依存 (飽和 z 不変性)。全ての子が飽和領域に留まる R 帰納。
K3734 定理 D の w<=0 枝の独立再導出 (一致)。

**定理 C (2 パイル併合)**: S >= 2、全スプリット m+b=S、R <= z で

    H(R,(m,b),z) = H(R,(S,),z+1)

証明: R 帰納・選択肢集合の完全一致。石除去子は (R-1,z) で併合 IH、
z 手は (R-1,z-1) で併合 IH、b=1 の 1 パイル除去子 (m,)@(R-1,z+1) は
石除去子の併合値と文字通り同一セル。z=0 の非対称 (RHS のみ z 手あり)
は領域 R<=z では R=0 基底にしか現れない。

**定理 C\* (万能パイル併合・主成果)**: パイル数 >=2 の任意の局面 X
(1 パイルを含む任意の分割、総石数 S >= 2)、R <= z で

    H(R,X,z) = H(R,(S,),z+1) = SAT(R,S)

**飽和領域 (z >= R) では局面の形状が完全に消え、総石数のみで値が
決まる。** 証明: R 帰納。石除去子は (R-1,z)、1 パイル除去子は
(R-1,z+1) [併合 IH + 飽和 z 不変性 (w<=-2)]、z 手は (R-1,z-1)。
2 パイル (m,1) の 1 パイル除去子は石除去子の値と同一セル。
パイル数 1 は補題 SAT そのもの。多パイル局面の値が飽和領域で
石の総数のみのゲームに崩壊する構造は、z 手の XOR (1^H) と飽和
領域の不変性が噛み合った結果。

**定理 U (uniformity)**: R <= z+1 で S の全スプリットが (R,z) で
mutually uniform。b=1 の非対称は一段下の定理 C (R-1 <= z) で消える。

**定理 W (frontier class)**: delta := R-z >= 2 で b >= delta の
スプリットは互いに uniform (任意の S, z, R)。本セッション前半の
frontier 観測 (T6: b >= S-t の uniform class) の定理化。石子は
delta-1 のクラス帰納、z 手子は同 delta で R 帰納。

**定理 T (strict zone 値転写、K3733 との共同)**: m >= b >= 2, j >= 0、
R <= z+2j+1 (レンズ t = k+2j+z-R で k <= t+1) で

    H(R,(m,b,1^j),z) = H(R,(k-1,1,1^j),z)

j>=1 は K3733 の構造定理 (無条件ステップ)、j=0 のゲートは定理 C に
より s = a (1 パイル除去子の値 = 石除去子の値) が保証され閉じる。
K3733-DELTA (1,753,488 セル) の経験則を、K3734-系 G (ゲート閉形式
+伝播不変量) とは独立のルートで定理化。両ルートの一致が相互検証。

## 系: ライン族深部の完全値プロファイル

ライン族 X=(m,b,1^j)、レンズ t、行 m+b+2j <= t では

    H(R,X,z) = 2·[R 奇] (R < S+[S 奇]) / S mod 2,  S=m+b+j, R=m+b+2j+z-t

行プロファイルは z について交互列 (2·[R奇]) の後、R >= S+[S奇] で
S mod 2 に落ちる。j>=1 を含む全行の深部値を初めて閉形式化
(K3732 の LAW-D/LAW-F は参照帯 m+b<=t+2 の境界構造)。

## 検証 (全 BAD=0、output/ 参照)

| モード | 規模 |
|---|---|
| C-THM (2 パイル併合) | S<=26, R<=z<=52: 182,520 |
| C-FORM (C x SAT 閉形式) | 同窓: 182,520 |
| E-CONS (engine=CxD=K3734-E) | (n,1), R<=z: 28,080 三者一致 |
| C\* (全分割形状 S<=12) | 89,355 (engine==merge==sat) |
| SAT-ZINV | 3,744 |
| U-THM (uniformity R<=z+1) | 26,544 |
| W-THM (frontier class) | delta 2..12: 5,236 |
| TRANS (strict zone) | k<=24, j<=8: 780,450 |
| C3/C4/J1 プローブ | 50,575+24,375+4,235 |

## 経験的観察 (open・有限窓)

1. **C の失敗地図**: 成立は R<=z (証明済み) と帯外 t=S+z-R<=0
   (窓内全成立; K3734-D の w>=n 安定化と整合)。中間帯 (t>=1, R>z)
   は一般的に失敗するが (dw=R-z, t) ごとの **z 閾値族** がある
   (閾値超えで成立に反転; cfail_map.py の表)。帯内成立例外 936・
   未認証一致 1,036。認証述語 predC (単一パイル z=0/1 値へのゲート鎖)
   は 0 違反 (証明構造の計算機確認)。
2. **frontier 偏差の一致**: 4,395 セル中 3,022 で偏差あり・1,373 は
   一致。delta=2, z=R-2, R 偶 で S 全域ほぼ一致 (例外 S=R-1)、
   R=2,z=0 は H(1,X,0)=1 / H(2,X,0)=0 (全 X、証明済み) の自明崩壊。
3. **遠方安定化の形状崩壊は不成立**: R-z >= S で値 = S mod 2 は
   一般形状で偽 ((1,1,1,1)@R-z=S、(5,2)@R-z=7 が反例)。形状依存
   の安定化閾値は未解決。

## 次課題

1. 中間帯 (0 < w < S) のクラス値の対角閉形式: delta>=2 の uniform
   class (定理 W) の値は未知。K3734 の対角座標手法 (D/E) の
   (m,b)-クラスへの適用 → (dw,t) z 閾値族の説明。
2. C 失敗地図の完全特性化 (閾値族の公式化) と偏差一致の切り分け。
3. 多パイルの遠方安定化閾値 (形状依存) の地図。
4. K3732 の PURE/FIT (LAW-D/LAW-F) の転写が値転写と z 閾値族で
   どう書き直せるか (境界 delta=2 の値はクラス値で決まる)。

## エピステミック定型

pinned engine model 447f639d セマンティクス内の命題。定理 C, C\*,
U, W, T, 補題 SAT は選択肢集合一致型 R 帰納による証明付き (有限窓
機械検証はアンカー)。失敗地図・一致構造は有限窓の経験的観測で
全称主張しない。11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。
adoption-pending scratch。WIN/LOSS 判定は chain-owner 専権。
check.py / build.py 未実行 (PC 到達不可・scheduled task)。
