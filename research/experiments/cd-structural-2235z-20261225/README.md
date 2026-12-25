# cd-structural-2235z (2026-12-25) — Lemma CD 構造恒等式（LEM-UV・LEM-NDINV・LEM-3PAIR・LEM-DBLSYM）と証明経路の地図

## 目的

K2569 残枝 **Lemma CD（type c/d ⟹ slack ≥ 4、⟺ ndiagMin ≤ 2·ncut5−8）**
の全称証明攻撃（1705z セッションの次課題1）。有限検証は奇数帯
622,388 類・偶数帯 505,864 類で反例 0（1705z キット）だが全称未証明。
本キットは (a) 証明に使える**構造恒等式 4 本を初等証明**で確立し、
(b) 恒等式で Lemma CD を「3 ペア端点範囲」という 1 次元問題に落とす
経路を定量化し、(c) 経路の到達率・残りの構造を両帯で完全に測定する。

## 主成果 1: 構造恒等式 4 本（全称・初等証明・K3317）

類 C（レベル q0・原始・点数 ≥ 5）、鏡映 σ、u = x−y・v = x+y、
U_T/V_T = 部分集合 T の u/v 値範囲、nd(T) = max(U_T, V_T)。

### LEM-UV（値対称性）

- type c（σ(x,y) = (−x,y)）: u(σp) = −v(p)・v(σp) = −u(p)。よって
  **v 値多重集合 = −u 値多重集合**（全点で全単射）で U_full = V_full。
- type d（σ(x,y) = (x,−y)）: u(σp) = v(p)・v(σp) = u(p)。**v 多重集合 = u 多重集合**。
- type a: u は σ 不変（u(σp) = u(p)）・v(σp) = 2−v(p)。
- type b: v は σ 不変・u(σp) = −u(p)。

これが a/b と c/d の挙動差の源: **a では u が鏡映で自由**（片側弧の
u 飽和が鏡映ペナルティなしで可能: M=883745・slack 0 は u 範囲 456
飽和に対し v 範囲 62 の「アンチ対角スリバー」5 点弧）、**c/d では
鏡映が u と v を束ねる**ため同じ構成が原理的に高くつく。

### LEM-NDINV（鏡映双対性）

任意の 5 点部分集合 T（対称類なら何型でも）:

- c/d: **V_T = U_{σ(T)}** かつ U_T = V_{σ(T)}。よって
  **nd(T) = max(U_T, U_{σ(T)})**・nd(σ(T)) = nd(T)。
- a/b: U_T = U_{σ(T)}・V_T = V_{σ(T)}・nd(σT) = nd(T)。

系: c/d 類では ndiagMin(C) = min_T max(U_T, U_{σ(T)}) に還元される。

### LEM-3PAIR（ペア均衡恒等式・証明の主道具）

σ 軌道を「ペア P = {p, σp}」と「不動点」に分け、ペアの
**u 端点集合** E(P) = {u(p), u(σp)}（type c: {x−y, −x−y}・
type d: {x−y, x+y}）、不動点は退化端点 E = {u(p*)} とする。
T = ペア P_i・P_j をフルに含む 5 点部分集合（残り 1 点は第三軌道の
点 p_m）とすると、A = E(P_i) ∪ E(P_j)、{a,b} = E(P_m) に対し

> **nd(T) = max( range(A ∪ {a}), range(A ∪ {b}) )**

（type c は v(p) = −u(σp) の符号正規化で同一式に落ちる。不動点は
a = b = u(p*)）。証明: U_T = range(A ∪ {u(p_m)))、V_T = range(A ∪
{u(σ(p_m))}) を LEM-NDINV で確認。**u 端点のみの 1 次元公式**で、
T の取り方（どちら側の単点か）に依存しない。

系（3 ペア経路）: nd(T) ≤ 3 軌道の u 端点範囲なので

> **ndiagMin(C) ≤ minTriple(C) := min over 軌道三つ組 of u 端点範囲**

### LEM-DBLSYM（倍化対称性ダイナミクス）

倍化写像 S(x,y) = ((x−y)/2, (x+y)/2)（K2568）の下で鏡映型は

| C の型 | SσS⁻¹ | 倍化像の軸 | census 型付け（level 2q0） |
|---|---|---|---|
| c | (x,y)→(−y,−x) | 反対角線 x+y=0 | **a**（wpp_x+wpp_y ≡ 0 mod 2q0） |
| d | (x,y)→(y,x) | 対角線 x=y | **b**（wpp_x = wpp_y） |
| b | (x,y)→(−x,y) | 縦軸 x=0 | **c**（wpp_x = 0） |
| a | (x,y)→(x,1−y) | 水平半整数軸 y=1/2 | **型付け不可**（wpp_y = q0 ≢ 0） |

E 類（w0x+w0y 奇）では S(C) は **2M・レベル 2q0 の census 類の整数
平行移動**（中心は (w0x−w0y, w0x+w0y)/(2q0) が正確値・census の wpp
はその mod 2q0 縮小で、差 τ = (wppPred−wppC)/(2q0) ∈ Z²）。
type b は常に O 類（w0x+w0y = 2w0x 偶）で像は半整数格子。
**c/d は倍化しても標準型付きの対称類に行き着くが、a の対称性は
census 型付けに不可視**（これが K2568 言葉での「c/d は倍化で
対称性を保ち a は保たない」機構の正確な形）。

## 主成果 2: 証明経路の地図（両帯での完全測定）

Lemma CD ⟸「minTriple ≤ 2n−8」（3 ペア経路）。到達率:

| 帯 | c/d 類 | 経路A 成立 | 率 | 違反 |
|---|---|---|---|---|
| 奇数（M ≡ 1 mod 4・M ≤ 4e6・q0 = 3..49） | 214,736 | 212,752 | 99.08% | 1,984 |
| 偶数（M ≡ 0, 2 mod 4・同域） | 186,952 | 185,716 | 99.34% | 1,236 |

違反類への精密化 2 ペア+単体経路（ndPair = min over (i,j,m) of
max(range(A∪{a}), range(A∪{b})))は更に 188（奇）/112（偶）を救済。
**残るハード類 1,796（奇）/1,124（偶）は 5 単体または 1 ペア+3 単体
の nd-argmin でしか境界に届かない**（例: M=106301・q0=5・slack 4・
nd-argmin は片側 5 点弧）。ハード類の slack 分布は最小 4
（M=106301 の 4 類のみ）で残りは ≥ 6 が大半（最大 534）:
**Lemma CD の余白は広いが経路 A では届かない**。全ハード類の明細は
threepair-hard-*.jsonl。

補助測定:

- **span-argmin 経路**: 「ある span-argmin 自身が uv ≤ 2n−8」は
  奇数帯 214,232/214,736（99.77%・違反 504）・偶数帯 186,716/186,952
  （99.87%・違反 236）。違反はすべて slack ≥ 6 で、救済部分集合は
  近軸フルペア+片側単点構成（例: M=3145・q0=3・type c・span-argmin
  2 フルペア構成の uv 52 > 境界 50 だが (±1,19) フルペア+左 3 点で
  uv 46）。tight な slack-4 c/d 24 類（6 オービット）はすべて
  span-argmin 自身が境界を達成。
- **H2（U_full ≤ 2n−8）は棄却**: 奇数帯 33,604 類・偶数帯 25,052 類
  の違反（k=3 の 6 点類では minTriple = U_full が必然）。全類の
  u/v 範囲を経由する証明は不可能で、部分集合の選択が本質。
- **H1（U_full = V_full）は両帯で 0 違反**（奇数 214,736・偶数
  186,952、census 関数の逐語移植で機械確認）。

## 主成果 3 (addendum・result 2): k=3 類の閉形式（K3318）

ちょうど 3 つの鏡映ペア（6 点・不動点なし）からなる c/d 類
（**k=3 類**）では:

- **K3-EXH**: 全 5 点部分集合が「2 フルペア+1 単点」型
  （5 = 2+2+1 以外の分割は存在しない・組合せ論的必然）。
- **K3-ND**: LEM-3PAIR が全 5 点部分集合にわたって exhaustive なので
  ndiagMin = min_m max(range(A_m∪{a_m}), range(A_m∪{b_m}))
  （**u 端点のみの 1 次元最小化と厳密一致**）。
- **K3-NCUT**: ncut5 の閉形式。
  type d: n = 1 + max(X, Y + y_(2))（X = 中心 range・Y = 最大半幅・
  y_(2) = 第 2 最大半幅・最小は最幅ペアの点を除いて達成）。
  type c: n = 1 + max(X_+ + x_(2), Yr)（鏡像）。
- **K3-RED**: Lemma CD の k=3 制限は 3 区間端点の有限次元不等式
  min_m max(range(A_m∪{a_m}), range(A_m∪{b_m})) ≤ 2·max(X, Y+y_(2)) − 6
  と**同値**（minTriple = U_full なので 3 ペア経路 = H2 と一致）。

機械確認（analyze_k3.js・全 k=3 c/d 類: 奇数 55,676・偶数 56,500・
census 逐語移植・奇数 49 秒・偶数 35 秒）: E1（ndiagMin == 1 次元
最小化）・E2（閉形式 == ncut5）とも **0 失敗**・Lemma CD 違反 0・
6 点 c/d 類はすべて 3 ペア構造（例外 0）。3 ペア経路違反類
（1,984/1,236）にもハード類（1,796/1,124）にも k=3 は一件もなく、
**k=3 では U_full = minTriple ≤ 2n−8 が両帯で成立**
（H2 の c/d 側違反はすべて k ≥ 4）。

### addendum 2: k=3 の緊密度（k3slack.js）

- slack（2n−4−nd）分布: 奇数帯 min 4（M=325・4 類）・偶数帯 min 8。
- **H2-k3 の隙間 h2slack = 2n−8−U_full: 奇数帯 min 0（M=325・4 類で
  等号・上側弧 {(−5,2),(1,6),(4,5)}・中心 (2/3,0)・S = 11・
  U_full = 16 = 2S−6）・偶数帯 min 4**。不等式
  U_full ≤ 2·max(X, Y+y_(2)) − 6 は改良不能。
- slack・h2slack はすべて偶数: 円の方程式の mod 2 により全類の全点で
  u ≡ M − w0x − w0y (mod 2)（K2563 L1 の M 偶数への同じ拡張・
  座標は常に整数）なので U_full・ndiagMin は常に偶数。

## 検証の構成

- **analyze_cd.js**（1705z センサス逐語移植 + u/v 範囲）: 奇数帯 49 秒・
  偶数帯 188 秒・決定的。出版帯キャリブレーション完全一致
  （奇数 125,888 類・slack≤4 76 類・偶数 99,136 類・slack≤4 24 類・
  l4viol 偶数 40 類すべて 1705z 出版値と一致）。
- **analyze_3pair.js**: ペア構造の再構成（pairCheckFail = 0・両帯
  全 c/d 類で鏡映ペア+不動点分解が点数と完全一致）+ minTriple
  （ソート済み端点上の 2 ポインタ窓）+ 違反類への ndPair 全探索
  （k ≤ 60）。奇数 41 秒・偶数 185 秒。
- **verify_3pair.js**（独立検証・別アルゴリズム）: 尺度 ≤ 18 の
  全対称類について全 5 点部分集合を直接列挙し、LEM-UV（型別の
  値対称）・LEM-NDINV（V_T = U_{σT} と nd 不変）・LEM-3PAIR
  （f=2 部分集合での恒等式の厳密等値）を検証。
  奇数帯 24,176 類・4,638,128 部分集合・377,808 f=2 で **0 失敗**。
  偶数帯 19,792 類・2,606,872 部分集合・256,792 f=2 で **0 失敗**。
  （a/b では LEM-3PAIR の式は成り立たないことを確認済み:
  c/d 限定の主張として正確に定式化。）
- **verify_dblsym.js**: E 類 7,480 個（M ≤ 2e5・q0 = 3..9）で
  LEM-DBLSYM を検証: 倍化像の積分性・wpp 予言（正確値と census 値の
  平行移動 τ による整合）・各点が 2M の rep 像であること・共役鏡映
  の閉包性・census 型付け（c→a・d→b・a→型付け不可）で **0 失敗**。
- **analyze_cd2.js**: span-argmin 経路の全列挙テスト（1705z セッション
  から再実行・偶数帯を追加）。
- 決定性: すべてのスクリプトはソート順固定・乱数なし。

## 定義（1705z キットから逐語）

類 = reps(M) の (x mod q0, y mod q0) 分割（gcd(ρx,ρy,q0)=1）、
点集合 = {(x+w0x)/q0, (y+w0y)/q0}（中心 w0/q0・半径² M/q0²）、
ncut5 = min over 5 点部分集合 of (max(range x, range y))+1、
ndiagMin = min over 5 点部分集合 of max(range(x−y), range(x+y))、
slack = 2·ncut5 − 4 − ndiagMin。対称タイプ（q0 奇で排他）:
a: w0x+w0y = q0・b: w0x = w0y・c: w0x = 0・d: w0y = 0。

## エピステミック状態

- **4 恒等式は全称・初等証明**（K3317 に証明本文）。機械検証は
  独立実装による確認（恒等式の数値側のみ: 証明は人力の初等論証）。
- **Lemma CD は有限観測のまま全称未証明**。本キットの成果は
  (1) c/d 限定の 1 次元端点問題への還元が 99%+ の類をカバーする
  こと、(2) 残り 0.66-0.92% のハード類の構造（片側弧 nd-argmin・
  slack は大きい）が特定されたこと、(3) a/b との非対称の機構
  （LEM-UV と LEM-DBLSYM）が原理的に説明されたこと。
- 次の一手: (i) ハード類の片側弧経路の一般化（5 単体 nd-argmin
  の uv 境界の直接評価）、(ii) k=3 類の閉形式は確立済み（主成果 3・
  K3318）なので、K3-RED の 3 区間端点不等式
  min_m max(range(A_m∪{a_m}), range(A_m∪{b_m})) ≤ 2·max(X, Y+y_(2)) − 6
  の全称証明（c/d 類の約 28% で Lemma CD が全称成立する）、
  (iii) LEM-DBLSYM と K2568 を組み合わせた「倍化像の対称性 ⟹
  ncut5 低下」の直接証明。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## ファイル

- `scripts/analyze_cd.js` — センサス逐語移植 + 全類 u/v 範囲（H1/H2/H3/H4）
- `scripts/analyze_cd2.js` — span-argmin 経路テスト（全 span-argmin 列挙）
- `scripts/analyze_3pair.js` — ペア構造再構成 + minTriple/ndPair 経路測定
- `scripts/analyze_k3.js` — k=3 類の閉形式・exhaustiveness 検証（K3318・addendum）
- `scripts/k3slack.js` — k=3 slack・h2slack 分布測定（addendum 2）
- `scripts/verify_3pair.js` — 恒等式の独立全列挙検証（LEM-UV/NDINV/3PAIR）
- `scripts/verify_dblsym.js` — LEM-DBLSYM の機械検証
- `scripts/inspect_cd.js` — 特定類の再構築・argmin 幾何出力
- `outputs/cdanalysis-summary-{odd,even}.json` — H1/H2 集計（両帯）
- `outputs/cdargmin-{odd,even}.json` — span-argmin 経路集計
- `outputs/cdargmin-viol-{odd,even}.jsonl` — span-argmin 違反類（504/236）
- `outputs/k3-summary-{odd,even}.json` — k=3 検証集計（55,676/56,500 類・0 失敗・addendum）
- `outputs/k3slack-{odd,even}.json` — k=3 slack 分布（min 4/8・h2min 0/4・tight 類明細・addendum 2）
- `outputs/cdanalysis-slack4cd-odd.jsonl` — tight slack-4 c/d 24 類（点集合つき）
- `outputs/cdanalysis-cdrec-{odd,even}.jsonl` — c/d 低 slack 類の記録
- `outputs/cdanalysis-abviol-{odd,even}.jsonl` — a/b 側の対照違反サンプル
- `outputs/threepair-summary-{odd,even}.json` — 3 ペア経路集計
- `outputs/threepair-viol-{odd,even}.jsonl` — C-3PAIR 違反類（1,984/1,236）
- `outputs/threepair-hard-{odd,even}.jsonl` — 2 ペア経路でも届かないハード類（1,796/1,124）
- `outputs/verify-3pair-{odd,even}.json` — 恒等式検証結果（0 失敗）
- `outputs/verify-dblsym.json` — 倍化対称性検証結果（0 失敗）
- `MANIFEST-sha256` — 全ファイル SHA-256

H2 違反の全リスト（奇数 33,604 件・3.3-4.3MB）はサイズのため Kit 収載外。
`node scripts/analyze_cd.js odd` で再生成可能（決定的・49 秒）。