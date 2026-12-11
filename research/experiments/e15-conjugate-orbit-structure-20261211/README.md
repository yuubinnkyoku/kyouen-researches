# e15 共役軌道の構造定理と「判定カテゴリ対応」の裁定（2026-12-11）

K2145（σ 共役定理: σ(P,Q)=(P,(D−P²)/Q) は e15 CF ステップ写像 τ を τ⁻¹ に共役、
τστσ=id）の直接の延長として、共役軌道対の**内部構造**（単元行列・イベント位置法則）
を定理化・機械検証し、K2145 が残した応用上の未解決「共役周期対の判定カテゴリ
(catMain/catFlip) 対応による判定費用半減の可能性」を**不支持**と裁定した。

11×11 空盤は UNKNOWN のまま。本 kit は歩行の構造理解と裁定資料のみを含み、
verdict は不消費、WIN/LOSS 裁定は chain owner 専限。

## 使用データ（provenance）

- **S1 57 分岐プローブ**: pinned kit `e17w6g_wave6g.js`（sha256 04869e4f… == pin）に
  cycle/judged-class の recording を追加した `e17s1_conj_probe.js` で、S1 gate
  （57/57 分岐の e12 機械列完全再現・judged-57 exact neither=412・boundD3 総和 5032、
  pinned check 全通過）を通過した上で、**1933 cycles・36920 judged-class records**
  を抽出した（`output/s1-cycles-summary.json` が slim 版。7.6MB の
  `s1-conj-records.json` は同 probe の再実行で再生成可能なため本 kit には同梱しない）。
  D の導出は published e11 の式（P=pq, C=p∓q, aL=9P±2C², D=aL·P）で BigInt 厳密。
- **production census（観測事実・参考）**: w6g main census の equal-λ 対
  (6,14)=1,107,244,314（#6: events=1, groups=71, classes=75 / #14: events=null,
  groups=75, classes=75）。

## 主張 1（単元行列定理）: T_B = T_A^T

周期 λ の τ-軌道 A の**単元行列**（monodromy）を
T_A = M_{λ−1}···M_1 M_0、M_j = [[a_j,1],[1,0]]（a_j はステップ j の CF 係数）とする。
B を A の σ-共役軌道（entry を σ(A の entry) とする）とすると

**T_B = T_A^T（転置）** が成り立つ。

*代数証明*: στσ=τ⁻¹（K2145）より、B の j ステップの係数は A の逆順ステップの
係数に一致する（state-level chain: σ(x_i)=y_{(λ−i) mod λ}、下記 V4 で全数検証）。
したがって T_B は T_A の**逆順積**であり、各 M_j は対称行列なので逆順積は転置に等しい。∎

機械検証: mod P=1,000,000,007 で 97/97（57 eventful + 40 zero-sample、
`conj_orbit_events.js` v3 BigInt）。うち λ≤5000 の 39 対は**厳密整数**（mod を含まない
BigInt そのままの積）でも T_B=T_A^T。独立実装 `conj_T_bigint.js`（v3 の mmulN を
全て BigInt 化した交叉検証）でも 97/97。

## 主張 2（イベント位置法則）: j ↦ λ−1−j（符号保存）

イベント状態（Q=±1）を位置と符号 (j, sgn) で記録するとき、A のイベント
(j, sgn) に対して B のイベントは (λ−1−j, sgn) として現れる（符号は保存）。

*機構*（2 行）: x_j=(P,+1) なら a=P+s なので x_{j+1}=τ(x_j)=(s, D−s²)、
よって σ(x_{j+1})=(s, (D−s²)/(D−s²))=(s,+1)。x_j=(P,−1) の場合も同様に
x_{j+1}=(s+1, (s+1)²−D) から σ(x_{j+1})=(s+1,−1)。σ(x_{j+1}) は B の
位置 λ−(j+1)=λ−1−j に置く（σ(x_i)=y_{λ−i}）。∎

機械検証: eventful 57 cycle 全てでイベント写像は "lam-1-j kept"（57/57、
符号反転・位置保存などの対立写像は 0）。**系: 共役対のイベント数は等しい**
（全イベントが j↦λ−1−j で全単射）。

## 主張 3（census）: equal λ ⇏ conjugacy

S1 の 1933 cycles のうち same-branch equal-λ 対は 20,976 組あるが、
**σ-共役（σ(orbit A) が orbit B と集合として一致）と機械検証されたのは 776 組
（3.7%）のみ**。残り 20,200 組は λ が等しくても共役ではない。

これは K2145 系の読み方に対する methodological caution である: K2145 は
「完全一致 λ 重複は偶然ではない」を主張するが、**逆（λ 一致 ⟹ 共役）は偽**。
w6g の非連続重複対 (6,14), (10,31), (11,33), (12,32) 等の共役性は、λ 一致だけからは
推定に留まる（witness 目撃でのみ確定できる）。

## 主張 4（応用の裁定）: 判定カテゴリ対応は不支持

K2145 が残した仮説「共役周期対は判定カテゴリ (catMain/catFlip) が対応し、
片方の判定歩行でもう片方を導出できて判定費用が半減する」は、S1 データでは
**支持されない**:

1. S1 の 776 共役対は**全て events=0・principal-zero**（prin>0 の対は 0/776）。
   判定カテゴリ (main/flip/both/neither) が現れるのは principal class のみなので、
   count-level の対応テストは vacuous（0/776 informative）。
2. 判定 count の一致（n・unreal 等 10 列、776/776 一致）は対照群でも頻出する
   （equal-λ 非共役 20,200 対中 10,438 対が一致）ので、共役の証拠にならない。
3. production の equal-λ 対 (6,14) は groups 71 vs 75 と不一致（entry-state 集合の
   対応は 1:1 でない）。
4. σ-witness は sparse（マッチ集合の σ-像の交差は 776 対中 142 対に ≥1、
   総 witness 391）。witness があった 562 class-対では (prin, hits, ph) が
   562/562 一致と**非対照的な正の事実**はあるが、これも principal class を含まない。

**正当な応用は「判定データの導出」であって「判定件数の半減」ではない**:
単元行列 T・イベント列・stride は逆行関係（σ(x_i)=y_{λ−i}・主張 1・2）から
相手側の歩行なしに構築可能で、こちらは歩行計算量の削減として実利用可能である。

## 予測（事前登録）

イベント数の系（主張 2）より: **w6g (6,14) が σ-共役対なら #14 の events は 1
でなければならない**（#6 は events=1）。#14 の events は現在 census で null
（旧観測）。pair chain が #14 に到達するか main chain の再歩行で #14 の
events が得られた時点で裁定可能: events=1 なら (6,14) 共役の強い証拠、
events=0 なら (6,14) は equal-λ 偶然一致（20,200/20,976 と同型）となる。

## 検証（全て出版日再実行・`output/conj-verify-rerun.log` 参照・依存なし BigInt のみ）

- **S1 gate** (`e17s1_conj_probe.js`): 57/57 分岐 MATCH、neither=412、
  boundD3=5032、1933 cycles / 36920 judged records 抽出（`s1-probe.stdout.log`）。
- **V1 共役 spot-check**: 97 orbit で τστσ=id・λ_B=λ_A、97/97 OK・0 fail。
- **V2 T-relation**: T_B=T_A^T 97/97（mod P）+ 39/39（λ≤5000 厳密 Z）+
  独立実装 97/97。
- **V3 domain scan**: v2 の 6 T-NONE 対象 10 orbit の領域/reduced 違反は 0
  （v2 の失敗は領域違反ではない → V5 のバグ説明と整合）。
- **V4 chain**: σ(x_i)=y_{(λ−i) mod λ} を 3 orbit で全数検証
  （58,102 + 188,754 + 197 states、0 bad）。
- **V5 census** (`conj_pair_analyze.js`): 776 共役 / 20,200 非共役、
  informative 0/776、対照群 10,438/20,200 count 一致。
  `output/conj-pairs.json` は slim 証拠表（776 対の λ・events・groups・判定 count・
  witness 数）。prinLive/fh 列と per-class corr 行を含む全文は
  `conj_pair_analyze.js` の再実行で決定論的に再生成可能。

## 実装上の教訓（重要・機械実証済み）

**mod-P 行列累算を Number（倍精度）で行うと積が ~1e18 > 2^53≈9.0e15 で静かに壊れる**。
v2 の「6 件の T-NONE」はこのバグであった（BigInt 化で 0 件、V3 の domain scan は
領域違反 0 でバグ説明と整合）。BigInt が使える環境では mod 演算も含め BigInt 一択。

## エピステミック状態

- 11×11 空盤は **UNKNOWN**。本 kit は verdict を消費しない。WIN/LOSS 裁定は
  chain owner 専限。pn/dn・solved 数は距離でも勝敗でもない。
- 本 kit の計算は全て pinned kit 数学（e11 D-式・e15 step map・K2145 σ）の
  有限計算であり、外部 walker には触れていない。
- check.py / build.py は checkout なしで未実行（慣例開示）。
