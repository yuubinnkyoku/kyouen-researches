# w76 proof: S3 分類と raw count の全称閉形式

記号: G = PGL(2,q)、P = P1(F_q)、|P| = q+1、|G| = q(q^2-1)。
g != 1 の不動点数 fp(g) は共役不変。flavor: split = fp 2、
nonsplit = fp 0、unipotent = fp 1。

## 補題 0（flavor の実現条件）

- 位数 3 元: split は 3 | q-1（x |-> omega x、omega は F_q の原始 3 乗根）。
  nonsplit は 3 | q+1（F_{q^2} モデル、x^2 - t x - 1 型行列）。
  unipotent（x |-> x + a、a != 0）が位数 3 なのは char 3 のみ。
  char 3 では 3 | q-1 も 3 | q+1 も不成立（q = 0 mod 3）なので
  位数 3 元は unipotent に限る（fp = 1）。
- 対合: 奇 q では split（fp 2）と nonsplit（fp 0）。char 2 ではすべて
  unipotent（fp 1）。

## 定理 A（類分類・類サイズ）

主張: (i) S3 の共役類は (flavor(sigma), flavor(tau)) で完全決定。
実現する組は: 奇 q では 3 | q-1 のとき (s,s), (s,n)、3 | q+1 のとき
(n,s), (n,n) の 2 類。char 2 では 1 類（sigma の split/nonsplit に応じ
(s,u) または (n,u)）。char 3 では (u,s) の 1 類。
(ii) |N_G(H)| = 12（奇 q、char 3 以外）、6（char 2、char 3）。
(iii) 類サイズ = q(q^2-1)/12（奇）、q(q^2-1)/6（char 2, 3）。

証明. (i) fp は共役不変なので組は類の不変量。逆方向は正規形で示す。
split sigma = x |-> omega x のとき、sigma を反転する元は
<sigma> の正規化群 N(<sigma>) = split トーラス T（位数 q-1、可換、反転しない）
とその外部 coset（antidiag 型 x |-> u/x、u は F_q* を走る）に分かれる。
tau_u = x |-> u/x は常に tau_u sigma tau_u = sigma^2
（tau_u omega tau_u(x) = x/omega）を満たし tau_u^2 = 1。
fp(tau_u) は x^2 = u の根の数で、u が平方のとき 2（split）、
そうでないとき 0（nonsplit）。各 flavor に (q-1)/2 個。
トーラスの共役（x |-> c x は tau_u を tau_{c^2 u} に送り、c^2 は
各平方類内を推移的に走る）により同 flavor の tau_u はすべて共役。
したがって (s,s), (s,n) は各 1 類。nonsplit sigma（F_{q^2} モデル）でも
同様に N(<sigma>)/T の coset（q+1 元）のうち対合が各 flavor (q-1)/2 個、
トーラス共役で各 flavor 内推移的、(n,s), (n,n) は各 1 類。
char 2 の split sigma では反転対合は同じ antidiag x |-> u/x で
x^2 = u は常にちょうど 1 根（Frobenius）なので fp = 1、全部で q-1 個。
nonsplit sigma では coset 内に対合 q+1 個（いずれも fp 1）。
char 3 の unipotent sigma = x |-> x + 1 に対する反転対合は
tau_a = x |-> a - x（a は F_q を走る）で q 個。tau_a は無限遠点と
a/2 を固定するので fp = 2（split）。
これらの計数は w76.js の LEVEL1 が per-C3 反転対合数
= 3 * classSize / #C3 として 18 体で実測確認している:
奇 q: (q-1)/2 + (q-1)/2、char 2: q-1（sigma split）または q+1（nonsplit）、
char 3: q。
C3 部分群の個数: split は q(q+1)/2（split トーラスの数が q(q+1)/2、
位数 q-1 の cyclic 群は位数 3 部分群をちょうど 1 個含む）、
nonsplit は q(q-1)/2、unipotent（char 3）は (q^2-1)/2（非自明 unipotent
q^2-1 個の半分）。
1 個の S3 は C3 をちょうど 1 個含むので
類サイズ = #C3(sigma flavor) * per-C3 反転対合数(tau flavor) / 3。
代入: 奇 q: q(q±1)/2 * (q-1)/2 / 3 = q(q^2-1)/12。
char 2: q(q+1)/2 * (q-1)/3 または q(q-1)/2 * (q+1)/3 = q(q^2-1)/6。
char 3: (q^2-1)/2 * q / 3 = q(q^2-1)/6。これが (iii)。
(ii) |class| = |G|/|N_G(H)| より |N_G(H)| = 12（奇）または 6（char 2, 3）。
w76.js は 18 体で N_G(H) を全要素走査により実測し、奇 q では 12
（H は self-normalizing でなく x |-> c/x 型の追加正規化元を含む）、
char 2・3 では 6（self-normalizing）を確認した。■

## 定理 B（fixfree の類別閉形式）

主張: fixfree(H)（H の非自明元の不動点和集合の補のサイズ）は
奇 q: (s,s): q-7、(s,n): q-1、(n,s): q-5、(n,n): q+1、
char 2: (s,u): q-4、(n,u): q-2、char 3: (u,s): q-3。

証明. split sigma = x |-> omega x、Fix(sigma) = {0, 無限遠}。
tau_u = x |-> u/x の不動点は x^2 = u の根（2 または 0 個）で
{0, 無限遠} と交わらない。sigma tau_u = x |-> omega u/x、
sigma^2 tau_u = x |-> omega^2 u/x の不動点は x^2 = omega u、
x^2 = omega^2 u の根。
3 | q-1 の奇 q では q = 1 mod 6 なので omega = g^((q-1)/3) は平方元
（(q-1)/3 が偶数）。よって u, omega u, omega^2 u の平方性は一致する。
(s,s)（u 平方）では tau, sigma tau, sigma^2 tau がすべて split で、
4 つの不動点集合 {0, 無限遠}, {±r0}, {±r1}, {±r2}
（r0^2 = u, r1^2 = omega u, r2^2 = omega^2 u、四つの定数が相異なるので
集合は互いに素）は 8 点。fixfree = q + 1 - 8 = q - 7。
(s,n)（u 非平方）では三つとも nonsplit、不動点は 2 点のみ、q - 1。
nonsplit sigma でも tau, sigma tau, sigma^2 tau の平方性は一致し
（F_{q^2} モデルの同様の計算）、(n,s) では三つの対合がすべて split
（6 点、Fix(sigma) = 空）で q - 5、(n,n) ではすべて nonsplit（0 点）で q + 1。
char 2 split sigma: Fix(sigma) = {0, 無限遠}、tau_u = x |-> u/x の
不動点は x^2 = u の唯一の根、sigma tau_u・sigma^2 tau_u の不動点も
x^2 = omega u・x^2 = omega^2 u の唯一の根で、5 点は相異なる。
fixfree = q + 1 - 5 = q - 4。nonsplit sigma では Fix(sigma) = 空で
3 対合の不動点 3 点、q - 2。
char 3: sigma = x |-> x + 1 は無限遠点のみ固定。tau_a = x |-> a - x も
無限遠点を固定し、有限不動点 a/2 をもつ。sigma tau_a = x |-> a - 1 - x、
sigma^2 tau_a = x |-> a + 2 - x はそれぞれ無限遠点と (a-1)/2、
(a+2)/2 を固定。和集合 {無限遠, a/2, (a-1)/2, (a+2)/2} は 4 点
（char 3 で 1/2、2/2、3/2 が非零なので相異なる）。
fixfree = q + 1 - 4 = q - 3。これは w75 の f6 = 1
（tau が sigma の不動点を固定する）と整合する。
すべて 18 体で w76.js の実測と一致。■

## 定理 C（raw count の全称閉形式）

R := (1/6) * sum_H fixfree(H)。fixfree(H) はどの非自明元にも固定されない
点の数で、各点は H の自由軌道（6 点）に属し軌道ごとに 6 点なので
R = 対 (H, 自由 H 軌道) の総数。
定理 A, B の類別会計: R = sum_c |class_c| * fixfree_c / 6。
奇 q（3 | q-1）: q(q^2-1)/12 * ((q-7) + (q-1))/6 = q(q^2-1)(q-4)/36。
奇 q（3 | q+1）: q(q^2-1)/12 * ((q-5) + (q+1))/6 = q(q^2-1)(q-2)/36。
char 2（sigma split、3 | q-1）: q(q^2-1)/6 * (q-4)/6。
char 2（sigma nonsplit、3 | q+1）: q(q^2-1)/6 * (q-2)/6。
char 3: q(q^2-1)/6 * (q-3)/6。
|G| = q(q^2-1) で割って
R/|G| = [3|q-1](q-4)/36 + [3|q+1](q-2)/36（char != 3）、
(q-3)/36（char 3）。任意の素数幂 q で成立。18 体で LEVEL1 実測と一致。■

## 定理 D（軌道重量恒等式）

6 点部分集合の G 軌道 O、K_O = stab_G(O)、
s(K) = K 内で O 上自由推移的に作用する S3 の個数とすると
sum_O s(K_O)/|K_O| = R/|G|、
N_exact = 6 R/|G| - 6 * sum_{|K|>6} s(K_O)/|K_O|。

証明: R = #{(H, O') : O' は H の自由軌道}。O' を含む G 軌道を O とすると
H <= stab(O') で、stab(O') は K_O と共役（O 内の代表によらず同型）で
s は共役不変。軌道 O の要素数は |G|/|K_O| なので
R = sum_O s(K_O) * |G|/|K_O|。両辺を |G| で割って第一式。
|K| = 6 かつ part [6] の軌道では K は S3 または C6 で s = 1 または 0
（C6 は S3 を含まない）。S3-regular 軌道数を N_exact とすると
R = N_exact * |G|/6 + sum_{|K|>6} s |G|/|K| で第二式。■
検証: w74 出版センサス（18 体）の [6] 型軌道に対し、位数プロファイルで
s を決定（S3: 1、S4: 4〔位数 4 元の有無で A4xC2 と識別〕、
D12: 1〔位数 6 元の有無で A4 と識別〕、S5: 10、A5: 0、C6: 0）して
sum s/|K| を計算すると定理 C の予測に 18/18 一致
（outputs/w76_theoremD.json）。

## 定理 E（char 2 の全称 N_exact）

q = 2^n に対し N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6。

証明: 定理 C, D より
N_exact = 6R/|G| - 6 sum_{吸収} s/|K| で、char 2 では
6R/|G| = [3|q-1](q-4)/6 + [3|q+1](q-2)/6 なので
吸収軌道（|K| > 6、s > 0、part [6]）が存在しないことを示す。
K の 6 点上の作用の核は 6 点をすべて固定する。PGL(2,q) で 3 点以上を
固定する元は恒等なので核は自明、K は S6 の部分群に埋め込まれ
S3 <= K <= S6、よって |K| は 720 以下。
Dickson の PGL(2, 2^n) の部分群分類（Borel、偶数位数 dihedral、
subfield PGL(2, 2^d)、A5。char 2 では S4/S5 型部分群は出現しない）:
- Borel: S3 を含まない（w75 L1）。
- dihedral D_{2m}（3 | m）: 6 点推移の S6 像は D12（六角形作用）だが
  char 2 では D12 型 6 点安定化は不成立（w75 L4）。
- subfield PGL(2, 2^d): d = 1 は S3 自身（|K| = 6、吸収でない）、
  d = 2 は PGL(2,4) = A5（S3 を含まず s = 0）、
  d = 3 は位数 504 で 504 は 720 を割らず S6 に埋め込めない、
  d >= 4 は位数 >= 4080 > 720。
- A5: 位数 6 の部分群を持たず s = 0。
よって吸収軌道は存在しない。■
機械確認: q=8: 1、q=16: 2、q=32: 5 はセンサスの S3-regular 総数と一致、
char 2 の 3 体は [6] 型で stab > 6 の軌道をもたない。

## 扱わない項目

w75 の予想 C1（char 2 で C3 型不出現）は本稿では未解決のまま。

## 観測（computed、全称未主張）

- 奇 q（q >= 7）で D12 [6] 軌道がちょうど 1 個（13 体すべて）。
- S4 [6] 軌道は q = 1 mod 4 のときのみ出現（18 体、q=9 を含む）。
- 次課題: これらの全称化、D12 軌道の構成、S4 の出現条件の証明。