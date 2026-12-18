# gap-8 予想の反例: edge チャネル case D の族A（Pell）パラメータ化と 3 つの決定的反例

*fast lane 2026-12-18 1815z セッション。機械検証は `scripts/`（Node.js v22・Python 3.12）。
依存: K2572（W・D・failure の定義）、K2615（span ≤ span_rot・witness-window）、
K2623（補題 0・gap-8 予想の open 記録）、K2629（10⁶ 修正完全センサス）、
K2630（補題 W2y・E2・4 Diophantine 条件への完全帰着）。*

## 0. 結論

**gap-8 予想（K2623: $W \equiv 2 \pmod 4 \Rightarrow D \ge W + 8$）は偽。**
3 つの決定的反例:

| $m$ | $k$ | $w$ | $W$ | $D$ | gap | $W \bmod 4$ |
|---|---|---|---|---|---|---|
| 7125677 | 35 | 101785 | 203570 | 203574 | 4 | 2 |
| 114432865 | 19 | 3010349 | 6020698 | 6020702 | 4 | 2 |
| 14074311985 | 19 | 370248451 | 740496902 | 740496906 | 4 | 2 |

いずれも $W \equiv 2 \pmod 4$（w2）かつ $D = W + 4$。最小反例は $m = 7125677 > 10^6$ で、
K2629 の修正完全センサス（$m \le 10^6$・脅威 0）と矛盾しない。
反例はすべて K2630 §10.5 の Diophantine 条件 **(D)**（隣接 deep シングル・
$\delta = |s_x - c| = 4$・$\mathrm{span} = b + H \in \{W, W+2\}$）の実現であり、
「条件 (D) は w2 で排除可能」という残課題の答えが**否定**であることを示す。

導出の流れ: §1 反例の明示構成 → §2 case D の全称パラメータ化（族A/族B 分離）→
§3 Pell 列挙と $k \le 3000$, $m \le 10^{12}$ での完全センサス → §4 S0 チャネルの
隣接族（負 Pell）→ §5 検証プロトコル → §6 エピステミック状態。

## 1. 反例の明示

$m = 7125677 = 13 \cdot 29 \cdot 41 \cdot 461$（4 素数とも $\equiv 1 \bmod 4$）。
type c コセット $B = \{(x,y) \in C_m : x \equiv 0 \bmod 4,\ y \text{ 奇}\}$ は
41 本の rung・162 点。脅威構成（5 点部分集合）:

$$\{(7124952, \pm 101645),\ (7125040, \pm 95277),\ (7124948, -101925)\}$$

- $\mathrm{span} = 101925 + 101645 = 203570 = 2w = W$（range_y 支配・range_x = 92）
- $\mathrm{span\_rot} = 203574 = W + 4$（$\delta = |s_x - c| = 4$・補題 E2 公式どおり）
- よって $W \le 203570$ かつ $D \le 203574$。

残る主張 $W \ge 203570$, $D \ge 203574$ は「span < 203570（resp. span_rot < 203574）
の 5 点部分集合は存在しない」の全列挙で検証（§5）。

$m = 114432865 = 5 \cdot 17 \cdot 557 \cdot 2417$、
$m = 14074311985 = 5 \cdot 17 \cdot 2789 \cdot 59369$（いずれも 4 素数 $\equiv 1 \bmod 4$・
41 rung・162 点）も同様:

- $m = 114432865$: $\{(114393264, \pm 3010273),\ (114427852, \pm 1071111),\ (114393260, -3010425)\}$
- $m = 14074311985$: $\{(14069441140, \pm 370248375),\ (14073302712, \pm 168548591),\ (14069441136, -370248527)\}$

3 クラス共通の構造（§2 の族A パラメータ）: 容器 rung $(c, H)$、そのすぐ内側の
隣接 rung $(s_x, b)$（$s_x = c - 4$・$b > H$: deep）、$c$ の外側に**ちょうど 1 本**の
rung $(p, h_p)$（入れ子条件 $|p - c| + h_p \le H$ を満たす）。

## 2. case D の全称パラメータ化（手証明）

設定は K2630 §10.3 のまま: edge 構成 = 2 つの垂直鏡映対 + シングル、
入れ子容器 $(c, H)$（$H = \max$ 高さ）、シングル $(s_x, \pm b)$。
case D = deep（$b > H$）・箱外・$\mathrm{span} = \mathrm{range}_y$。
w2 クラスでは補題 W2y により in-zone 構成の span は自動的に range_y。

**補題 FA1（deep シングルは内側隣接）** *case D の $|s_x - c| = 4$ なら $s_x = c - 4$。*
証明: $s_x = c + 4$ とすると円の方程式から
$b^2 - H^2 = c^2 - s_x^2 = -8(c+2) < 0$（$c > 0$）となり $b < H$、deep に矛盾。∎

**補題 FA2（w2 の case D は族A）** *w2 クラスの case D 脅威では $b \equiv H \pmod 8$
かつ $\mathrm{span} = b + H = W$。*
証明: 隣接 rung 方程式（FA1 の $s_x = c-4$ で $c^2 + H^2 = s_x^2 + b^2$ より）
$b^2 - H^2 = (b-H)(b+H) = 8(c-2)$。$c \equiv 0 \pmod 4$（補題 0）より
$v_2(c-2) = 1$、よって $v_2(b-H) + v_2(b+H) = 4$。w2 では
$\mathrm{span} = b+H \in \{W, W+2\} \equiv 2 \pmod 4$（W2y）なので
$v_2(b+H) = 1$、したがって $v_2(b-H) = 3$ すなわち $b \equiv H \pmod 8$。
また $\mathrm{span} = W + 2$ とすると $W = b+H-2 \equiv 0 \pmod 4$ で w2 に矛盾するから
$\mathrm{span} = W$。∎

（対比: $b \equiv -H \pmod 8$（族B）では $b + H \equiv 0 \pmod 8$ となり
$\mathrm{span} = W$ なら $W \equiv 0 \pmod 4$。純構成では実際 $W = 8j$ となり
w2 スコープ外（$m = 1325$: $W = 728$, gap $= 4$, $W \equiv 0$ が実証・K2630 §10.4(D))。

**定理 FA3（族A Pell 面）** *族A（$b \equiv H \bmod 8$）の case D 構成は
$b - H = 8k$（$k \ge 1$ 奇）・$b + H = 2w$（$w$ 奇）とおけて*
$$c = 2 + 2kw,\quad H = w - 4k,\quad b = w + 4k,\quad s_x = 2kw - 2,\quad m^2 = (4k^2+1)(w^2+4).$$
*$4k^2+1 = a^2 s$（$s$ squarefree）とおくと $s \equiv 5 \pmod 8$ で*
$$w^2 - s\,e^2 = -4,\qquad m = a\,s\,e\ (e\ \text{奇}).$$
証明: $b-H = 8k$, $b+H = 2w$ を $8(c-2) = (b-H)(b+H) = 16kw$ へ代入して $c = 2+2kw$。
$c \equiv 0 \pmod 4$ より $2 + 2kw \equiv 0$、$w$ 奇より $k$ 奇。
$H > 0$ より $w > 4k$。$m^2 = c^2 + H^2 = (2+2kw)^2 + (w-4k)^2$ を展開すると
$4 + 8kw + 4k^2w^2 + w^2 - 8kw + 16k^2 = (4k^2+1)(w^2+4)$。
$s$ squarefree かつ $s \mid m^2$ より $s \mid m$、$m = s m'$ とおくと
$s m'^2 = a^2 (w^2+4)$、$\gcd(a, s) = 1$ より $a \mid m'$、$m' = ae$ で
$w^2 + 4 = s e^2$。$w$ 奇より $w^2 + 4 \equiv 5 \pmod 8$、$e$ 奇より $s \equiv 5 \pmod 8$。∎

**系 FA4（族A 脅威条件）** *w2 族A クラスが case D で脅威（$D \le W+6$）となるのは*
$$W = 2w$$
*のとき、かつそのときに限る。このとき $D \le 2w + 4 = W + 4$ で gap $\le 4$。*
証明: 構成の span は $2w$ なので $W \le 2w$。脅威は $2w \le W + 2$。
$W \equiv 2w \equiv 2 \pmod 4$ より $W = 2w - 2$ は不可能。∎

## 3. Pell 列挙と完全センサス（機械・決定的・有限）

`scripts/explore2.js`（族A スキャン）: $k \le 3000$（奇）・$m \le 10^{12}$ の範囲で
定理 FA3 の Pell 方程式 $w^2 - s e^2 = -4$（$s = \mathrm{squarefree}(4k^2+1)$、
$s \equiv 5 \bmod 8$ のみが解を持ちうる）の全解を列挙（単軌道の seed+unit orbit、
一般 $s$ は連分数展開・BigInt）。**64 クラス**（`outputs/famA_classes.json`）。

各クラスで $N_{\mathrm{beyond}} = \#\{x > c \text{ の B-rung}\}$ を計算
（`outputs/famA_results.json`）:

- ヒストグラム: $N=0$: 49、$N=1$: 6、$N \ge 2$: 9 クラス。
- 前セッションの kill 補題（$N_{\mathrm{beyond}} \ge 2$ なら脅威消滅）と
  今回の完全 W/D センサスは整合: $N \ge 2$ の 9 クラスはすべて $W < 2w$。
  $N = 0$ の 49 クラスもすべて $W < 2w$（機械観察・範囲内）。
- $N = 1$ の 6 クラスのうち 3 クラスが $W = 2w$（脅威実現・§1 の反例）、
  残り 3 クラス（$m = 77285$: $W = 6120$、$m = 2053414445$: $W = 22493618$、
  $m = 661193074165$: $W = 14291382408$）は内側構成により kill（$W < 2w$）。

**完全センサス**（`scripts/famAcensus.js` → `outputs/famA-census-wd.jsonl`）:
64 クラスすべての $W, D$ を厳密計算し、
**w2 かつ gap $\le 6$ はちょうど 3 クラス（§0 の反例）、
それ以外の w2 18 クラスは gap $\ge 224$、$W \not\equiv 2$ クラスを含め違反なし**。
すなわち $k \le 3000$, $m \le 10^{12}$ の族A にはこれ以上の反例はない。

列挙の構造検証: $k = 19$（$s = 5$）では Pell 解は $(w, e) = (L_n, F_n)$（Lucas/Fibonacci・
$n$ 奇・$3 \nmid n$）で、14 クラス（$F_{11}$ から $F_{49}$ までの該当番号すべて）が
過不足なく列挙されている。$k = 35$（$s = 29$）は 4 クラス、$k = 9$（$s = 13$）は 6 クラス。

## 4. S0 チャネルの隣接族（負 Pell・手帰着＋機械スキャン）

**補題 S0A（S0 隣接シングルの全称帰着）** *S0 脅威（shallow 箱内シングル・
$\delta = 0$・$\mathrm{span\_rot} = 2H$・$2H = W + 4$）でシングルが容器に隣接
（$|s_x - c| = 4$）なら、内側隣接は universally $m = 5$ のみで非脅威、
外側隣接は $H = 2u + 3$、$c = (3H-13)/2$、$b = H - 6$、$s_x = c + 4$ と書け*
$$m^2 = 13(u^2 + 1),\qquad m = 13n,\qquad u^2 - 13 n^2 = -1,$$
*かつ $u \equiv 2 \pmod 4$（$H \equiv 7 \bmod 8$）は自動。*
証明: 外側隣接 $s_x = c+4$ と $b = H - 6$（隣接 rung 方程式
$H^2 - b^2 = 8(c+2)$ に $H - b = 6$ を代入）から $c = (3H-13)/2$。
$m^2 = c^2 + H^2 = 13((H-3)^2 + 4)/4 = 13(u^2+1)$（$u = (H-3)/2$）。
$13 \mid m^2$ より $m = 13n$ で $u^2 - 13n^2 = -1$。負 Pell の解は
$u + n\sqrt{13} = (18 + 5\sqrt{13})^{2j+1}$ 型で $u$ は常に偶、
$u^2 = 13n^2 - 1 \equiv 4 \pmod 8$（$n$ 奇）より $u \equiv 2 \pmod 4$。∎

**機械スキャン**（`scripts/s0scan.js` → `outputs/s0-channel-scan.jsonl`）:
負 Pell の最初の 4 解（$m = 65, 84305, 109427825, 142037232545 \le 1.5 \times 10^{11}$）
はすべて S0 構造（容器・隣接シングル・ダイヤ条件）を実現するが、
**4 クラスとも $W \equiv 0 \pmod 4$ で $2H \ne W + 4$（kill）・脅威 0**。
（有限観察: この 4 クラスでは $W \equiv 0 \bmod 4$ が揃う。範囲外は open。）

## 5. 検証プロトコル（反例 3 個の二重・三重検証）

主張「$W = 2w$, $D = 2w+4$」は (i) 構成が span $= 2w$・span_rot $= 2w+4$ を
達成すること（自明・直接計算）と (ii) それ未満の span/span_rot の 5 点部分集合が
存在しないこと、の 2 つに分解される。(ii) を複数の独立実装で検証した:

1. **WDfast**（`scripts/core.js`）: 候補 span 集合上の二分探索 + sliding window。
   事前校正: 既知クラス（$m = 5, 25, 65, 85, 425, 1325, 20905$ 等）の
   公表値と全一致（`outputs/validate.json`）、および全 64 族A クラス中
   $n \le 60$ の 26 クラスで全 5 点列挙 WDbrute と W/D 完全一致
   （`outputs/wdfast-wdbrute-crosscheck.jsonl`・ok=26 bad=0）。
2. **枝刈り全列挙**（`scripts/verify.js` `ce` モード）: x ソート + x-spread 枝刈り
   5 重ループで「span < $2w$（resp. span_rot < $2w+4$）の 5 点部分集合」を
   全数走査。WDfast とは独立なアルゴリズム。3 反例とも存在せず
   （`outputs/ce-*.json`・走査部分集合数 4612/1338, 36542/4148, 12804/2476）。
3. **Python 独立実装**（`scripts/verify_ce.py` → `outputs/counterexample-verification-python.json`）:
   rung 生成（ガウス整数・native big int）・同一の枝刈り全列挙・脅威構成の
   span/span_rot 直接計算を JS と共有コードなしで再実装。
   3 反例とも CONFIRMED、走査部分集合数も JS と完全一致
   （= 両実装が同一の全列挙を実行した相互確認）。
4. **rung 集合の 3 方法検証**: Number ガウス列挙（core.js）= BigInt ガウス列挙
   （`verify.js bigreps`・3 反例すべて 41 rung・完全一致）= 直接 x-scan
   （`verify.js scan`・$m = 7125677, 114432865$ で 41 rung・完全一致。
   $m = 14074311985$ は $3.5 \times 10^9$ 回の isqrt で計算不能のため、
   BigInt 実装との一致と各 rung の円上・パリティ assert で代替）。
   なお 3 反例の $m$ はいずれも素因数分解の指数が 1 で、ガウス積の
   中間値が $2m \le 2.9 \times 10^{10} < 2^{53}$ に収まるため
   Number 演算の丸め誤差は構造的に発生しない。

## 6. エピステミック状態（1815z 時点）

- **反例 3 個（機械・決定的・有限）**: gap-8 予想は反例により解決（偽）。
  K2630 §10.5 の条件 (D) は w2 で排除できない。
- **全称（手証明・初等）**: 補題 FA1・FA2・定理 FA3・系 FA4・補題 S0A。
  いずれも円の方程式と K2623 補題 0 のみを使用。
- **完全機械センサス（範囲内）**: 族A $k \le 3000$, $m \le 10^{12}$（64 クラス・
  反例はちょうど 3）。S0 隣接族の最初の 4 解（脅威 0）。
- **open**: (a) 族A の範囲外（$k > 3000$・$m > 10^{12}$・負 Pell 第 5 解以降）、
  (b) 族B の kill 版（$W = b+H-2 \equiv 2 \bmod 4$ となる補助 W-達成構成の有無）、
  (c) S0 非隣接シングル、(d) S+・X チャネル、(e) arc/other チャネル、
  (f) 修正予想「$W \equiv 2 \pmod 4 \Rightarrow D \ge W + 4$（gap $\ge 4$）」の全称証明。
  修正予想は 10⁶ センサス・族A 完全センサス・S0 スキャンと整合する。
- **T1・n11 測定系への影響**: gap-8 を全称補題として用いる導線は
  「$m \le 10^6$ で有限検証済み」に格下げするか gap $\ge 4$ に置き換える必要がある。
  本反例は $m \ge 7125677$ にのみ存在し、n11 の測定・判定には直接影響しない。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。実行環境は scheduled task（PC 非到達）。
