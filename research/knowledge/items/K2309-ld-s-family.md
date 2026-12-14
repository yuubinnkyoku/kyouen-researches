---
id: K2309
title: "LD-s(a,c,s,t)族（s≥0一般化・groundwork）: 25非Vチェーンcensus全99メンバースロットで出版4族（RS/LD/XR/HD）に唯一解けなかった状態=chain idx 20のm=20メンバーがs=2で閉じcensus完全分類完了——inc閉形式は4変数多項式恒等式として厳密代数証明（2つの表示・s=0/1特殊化はK2305出版形式と係数正確に一致・−F(s−1)項がnaive拡張の7ずれの正体）、文法は1,966点ボックス+遠点でbyte-exact有限検証（sブロックのs回反復・BFS経路抽出で構造確定・chains 15/17/18/20全12メンバーのBFS経路がテンプレートに一致）、cap-20窓[3,22]で88予測=85出版+3新規(s=2)のうち31到達（m=21状態はinc 420=20·21でキャップちょうど上）、個別文法residual 8→7、**sufficiencyはPart Sで全称記号証明済み（複合変数P:=s·c＋RS矩形パターン・4ラン・2回実行byte-identical）——K2309はprovedへ昇格**"
kind: theorem
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, ld-left-drift-family, ld-s-family, exchange-graph, census-reconciliation, reachability-grammar, inc-closed-form, budget-visibility, inc-sublevel-visibility]
aliases: [ld-s-family, ld-s-generalization, chain-20-closure, census-complete-classification, s-ge-2-extension, ldss-groundwork]
relations:
  - type: extends
    target: K2305
    note: "K2305の出版LD族のドメイン壁 s∈{0,1} を自然な全域 s≥0 へ一般化した LD-s(a,c,s,t)(m) = {−(a+1)}∪[−c,−c+s]∪[s,s+t]∪[4+s+t,4m]、ドメイン a>c≥2, s≥0, t≥0、関係式 m=a+(s+1)c+2s+3t+7（s=0: a+c+7+3t、s=1: a+2c+9+3t は**出版K2305関係式と正確に一致**、LD-s⊃LD byte-exact、真に新しいのはs≥2）。文法は出版LDのs=1ブロック [(2,3)^(c−1),(2,2),(2,3)] をs回反復: (0,0),(0,1)^a,(1,1),(1,2)^c,(2,2),(2,3),[…]^s,[(3,3),(3,4)]^t（s=2のcensus実例でBFS経路抽出により構造確定、1,966点ボックス s∈[0,6]×c∈[2,8]×t∈[0,4]×a∈[c+1,c+8]+遠点6点でbyte-exact有限検証・経路inc==norm inc==閉形式。**全称sufficiency証明は次課題**）。incは**厳密代数証明（4変数多項式恒等式・Faulhaberテレスコープ・負ブロック境界でも有効）**: inc = m²+(a+1)²+Σ_{i=0}^{s}(c−i)²−(s+t+1)²−(s+t+2)²−(s+t+3)²−F(s−1) = m²+(a+1)²+Σ_{i=0}^{s}(c−i)²−3t²−(12+6s)t−(2s³+15s²+73s+84)/6（s=0/1特殊化は出版K2305 inc形式と係数正確に一致。**−F(s−1)項が鍵**: 出版形式のnaiveな3平方拡張はこれを落とし、最初のB(s)/C(s)フィットはs=2で7ずれた。C(s)=3s²+12s+14+F(s−1)。1,008点数値グリッド・ゼロ失敗）"
  - type: extends
    target: K2307
    note: "K2307が残課題とした個別文法8本のうち**chain idx 20を閉じた（残り7本）**。25チェーン99メンバースロットを出版4族（RS/LD/XR/HD）の形状ソルバで全分類したところ、**唯一の未解スロットが chain 20 m=20 [[−4,−4],[−2,0],[2,2],[6,80]]**（s=2が必要で出版LDドメイン外）。chain 20 = LD-s直線 a+2s=7, c=2, t=0（(7,0)@16, (5,1)@18, (3,2)@20、inc 310/336/370、byte-exact、m=20メンバーはRS/LD/XR/HDいずれにも解けない）。LD-s追加後は**census全スロットが少なくとも1つの出版族に解ける（1→0）——25チェーンcensusの完全分類**。chains 15/17/18もLD-s線として記録（15: a=c+1線、17: c=2 a-walk線、18: a=c+2線、いずれもs=t=0、出版LDで既にメンバー解決可能・BFS経路は族テンプレートに一致。これらのresidual扱いは帳簿上の慣例の問題で所有者記録事項）。窓[3,22] cap 20m: 88ドメイン予測=85出版(s≤1)+3新規(s=2)（(3,2,2,0)@20, (4,2,2,0)@21, (5,2,2,0)@22）、到達は**inc劣位集合と正確に一致**（Addendum 10の議論）して31状態=29出版+2新規、m=21状態はinc 420=20·21で**キャップちょうど上**、m=22状態は474>440で34超過。**(4,2,2,0)@21はどの出版チェーンにも属さない正直なシングルトン**（census外で最初のLD-sのみ可視状態）、(3,2,2,0)@20はchain 20のm=20メンバー"
  - type: related
    target: K2306
    note: "可視性=inc劣位集合の議論（Addendum 10 erratum: BFSは累積経路incをキャップし、incは経路独立、ゆえに可視⟺inc≤cap）の4番目の族への適用。HD/XRと違いLD-sのinc−20mは(s+1)²c²を含み4変数の2次形式に因数分解されないため、可視領域は楕円ではなく(s,t)ごとの(a,c)2次曲線族——窓内では点別判定で機械検証（88予測全点でBFS受理と一致）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-groundwork-0427z-20261214/scripts/ldss_groundwork.py
    role: verifier
    note: "LD-s groundwork検証キット（parts G/X/B/E・LDSS_GROUNDWORK_OK・90,031チェック・2回実行byte-identical）。G: 文法リプレイ1,966点（ボックス+遠点6点、byte-exact・経路inc==norm==閉形式）。X: inc閉形式の4変数多項式恒等式（Faulhaber、2つの表示、s=0/1特殊化==K2305出版形式、1,008点数値グリッド）。B: census調整（chain 20全3メンバーbyte-exact・inc三重一致、m=20メンバーの4族全否決+LD-s解決、99スロット完全分類1→0、chains 15/17/18のLD-s線記録、オーバーラップLD-s|_{s≤1}==LD）。E: 窓会計[3,22] cap 20m（88=85+3予測、31=29+2到達、inc劣位集合との点別一致、形状違反ゼロ・予測外ゼロ、新規2状態のcensus所属確認）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-groundwork-0427z-20261214/scripts/classify25.py
    role: source
    note: "25チェーン99メンバースロットのRS/LD/XR/HD(+LD-s)形状分類スクリプト（outlier発見の動機となった分類。LD-sソルバはldss_groundwork.py内蔵版が本番）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-groundwork-0427z-20261214/output/ldss-groundwork-log.json
    role: data
    note: "54機械ログ行（checks: 90,031、到達LD-s形状状態の全列挙を含む）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-groundwork-0427z-20261214/README.md
    role: documentation
    note: "キットREADME（Part S設計の初版: (σ,H)ブロック不変量、複合変数、積下界補題、4場合分割。実装時に設計は修正された——複合変数はY=(s+1)cでなくP:=s·c、積下界補題は不要（RS矩形パターンが両積を吸収）、ボックス仮定は単独では帰納的でなく矩形が正しい不変量、census skipはy−x∈{0,−2}でy−x=2は合法。修正の全記録はAddendum 14）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-symbolic-0446z-20261214/scripts/ldss_symbolic.py
    role: verifier
    note: "Part S本体: LD-s文法の全称sufficiency記号証明（8変数アフィンプローバ A,C,S,T,P,U,V,W、逐次正確最小化、RS set_run/矩形パターン流用）。4ラン: (1)s=0 (2)s=1（出版LD証明をこのプローバで再現、P:=0/P:=C） (3)s≥2,t=0（矩形v∈[0,S−1],w∈[0,(S−1)(C+1)]上の汎用ブロック遷移＋オンカーブコーナー(S,S(C+1))での境界ブロックJ=−1正確——close がブロック3をシングルトンにし、最終(2,3)はy−x=2合法で両ブロック落下、4ブロック最終形に直結） (4)s≥2,t≥1（全S+1ブロック汎用、最終ブロック出口==ラウンド入口E(S+1,S+3T+6)は複合座標でP,S項が相殺、ラウンドgeneric q∈[0,T−1]+最終q=T）。ループ足場（オンカーブ連鎖・extras/rounds反復）は宣言済み標準算術、他は全機械検証。486 concrete spot リプレイbyte-exact、2回実行byte-identical"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ldss-symbolic-0446z-20261214/output/ldss-symbolic-log.json
    role: data
    note: "Part S機械ログ（4ラン・7エントリ・0失敗）"
---

# LD-s族: LDのs≥0一般化（inc・sufficiencyとも証明済み、census完全分類）

## 1. 対象と主張

K2305の出版LD族のドメイン壁 s∈{0,1} が人為的かどうかの問い（きっかけは25チェーンcensusの全メンバー分類）に対する**groundwork levelの回答**:

- **主張1（PROVED・inc）**: LD-s(a,c,s,t)のinc閉形式は上記2つの表示で厳密代数証明された（4変数多項式恒等式、フィッティングなし、s=0/1特殊化は出版形式と係数正確に一致）。
- **主張2（PROVED・census）**: 25チェーンcensus全99メンバースロットのうち出版4族に解けない唯一の状態はchain 20 m=20であり、LD-s(3,2,2,0)として解ける。LD-s追加後censusは完全分類される（1→0）。
- **主張3（PROVED・sufficiency、Part S）**: 文法テンプレート（s=1ブロックのs回反復）は全ドメインa>c≥2, s≥0, t≥0でW(m)からLD-s(a,c,s,t)(m)へ到達する全称sufficiencyが記号証明された（ldss-symbolicキット、Addendum 14。1,966点byte-exact有限検証から全称へ昇格）
- **主張4（窓内のみ・necessity）**: 窓[3,22] cap 20mで到達LD-s形状状態は全て関係式を満たし予測一覧内。窓外は未証明。

## 2. 方法

classify25.pyによるcensus全分類がoutlierを特定（chain 20 m=20、s=2が必要）。文法はs=2実例のBFS経路抽出で構造確定（s=1ブロックの反復）。incはFaulhaberテレスコープ（負のブロック境界でも成立: F(n)−F(n−1)=n²が多項式として恒等だから）で4変数多項式として導出し、2つの表示（3平方表示とB(s)/C(s)表示）の恒等式、s=0/1特殊化、1,008点数値グリッドを機械検証。naiveなB/Cフィットがs=2で7ずれた原因は−F(s−1)項の欠落（C(s)=3s²+12s+14+F(s−1)）。窓会計はAddendum 10のinc劣位集合議論を適用。90,031チェック、2回実行byte-identical。

## 3. 未解決・次課題

- **Part Sは完了（Addendum 14）**: 全称sufficiency記号証明、K2309はprovedへ昇格済み。設計からの修正3点（複合変数P:=s·c、矩形が正しい不変量、census skipはy−x∈{0,−2}）はAddendum 14に記録。
- **必要性方向**: 窓外での「到達可能LD-s形状状態⇒関係式」の全称証明（LD/XR/HDと共通の残課題）。
- 個別文法**残り7本**（RS線{10,13,16,23}+LD線{15,17,18}）の族化。K2307の「オーバーラップ構造の示唆」予想（残るone-offチェーンも既知族とのオーバーラップラインを低端に持つ2パラメータ族の対角線として組にできるか）の最初の検証候補はRS線4本。
- chains 15/17/18のresidual扱い（帳簿慣例の質問）: メンバー解決可能+BFS経路が族テンプレートに一致しており、「線として閉じた」と数えるかは所有者の判断。
