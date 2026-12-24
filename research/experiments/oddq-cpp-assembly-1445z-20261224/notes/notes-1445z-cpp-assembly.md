# 1445z CPP-ASSEMBLY: ZT-CHAR の証明と T3-CF 組立の全列閉包

本セッション第2成果。K3195 (CPP-CORE) が残した T3-CF 組立の残余
（u-因子の ε₁ 依存と接線列）に直接攻撃し、次を得た:

1. **ZT-CHAR（proved）**: χ(Z̃(c,Q)) の完全閉形式
2. **DISC-CHAR（proved; CORE+ZT-CHAR の系）**: χ(t_a+t(Q)) の全類での明示形
3. **COMP-CF（computed, 0/384）**: 組立残余 S(a,P) の rank-1 閉形式
4. **TAN-CF（computed, 0/51）**: 接線列の閉形式
5. **組立の全列閉包（computed）**: sec 列 + 接線列で T3-CF が
   「per-entry 検証済みの RHO-TRANSFER + proved/in-framework 要素 +
   COMP-CF + TAN-CF」の合成として per-entry 再現される。

記号は K3195 キットに準ずる。追加: ω := g2^{(q−1)/2}（ω² = θ、
ω^{q+1} = −1）、ε(u) := η(1−θ^u)·ω^{u−h} ∈ {±1}（u ∈ [1,q]、
anchor_full.py の eps export、η(x) := x^{(q−1)/2}）、
Cstar := ω^{−d}·g_d^{(q−1)/2} ∈ GF(q)*。

## §1 ZT-CHAR（proved）

**定理 (ZT-CHAR).** 全類 c・対代表 Q（Q ≢ c, d−c mod (q+1)）に対し

**χ(Z̃(c,Q)) = (−1)^{c+m}·χ(Cstar)·ε(u₁)·ε(u₂)**

u₁ := (Q−c) mod (q+1) ∈ [1,q]、u₂ := (d−c−Q) mod (q+1) ∈ [1,q]、
m := (u₁+u₂−d+2c)/(q+1) = **[Q<c] + [c+Q>d]**（wrap 位数、0..3）。

### 証明

η の GF(q)* 上への制限は χ（x^{(q−1)/2}）。Z̃ ∈ GF(q)（K3195 §3）なので
χ(Z̃) = η(Z̃)。η は K* 上乗法的で、各因子を計算する:

- η(g_c⁴) = g_c^{2(q−1)} = θ^{2c}
- η(θ^{3c}) = (−θ^{−1})^{3c} = (−1)^c·θ^{−3c}
- η(1−θ^u) = ε(u)·ω^{h−u}（ε の定義から恒等式; u は [1,q] の lift）
- η(g_d) = g2^{d(q−1)/2}
- η(D^{−2}) = D^{−(q−1)} = −1

積:
η(Z̃) = θ^{2c}·(−1)^cθ^{−3c}·ε(u₁)ω^{h−u₁}·ε(u₂)ω^{h−u₂}·g2^{d(q−1)/2}·(−1)
      = (−1)^{c+1}·θ^{−c}·ε(u₁)ε(u₂)·ω^{2h−u₁−u₂}·g2^{d(q−1)/2}

ここで ω^{2h} = θ^h = −1、u₁+u₂ = d−2c+m(q+1)、ω^{q+1} = −1 なので
ω^{2h−u₁−u₂} = −ω^{−(d−2c)}·(−1)^m。よって

η(Z̃) = (−1)^{c+m+2}·θ^{−c}·ω^{2c}·ω^{−d}·g2^{d(q−1)/2}·ε(u₁)ε(u₂)
      = (−1)^{c+m}·(θ^{−1}ω²)^c·Cstar·ε(u₁)ε(u₂)
      = (−1)^{c+m}·Cstar·ε(u₁)·ε(u₂).   ∎

（θ^{−1}ω² = 1、Cstar = ω^{−d}g2^{d(q−1)/2}。右辺は GF(q) の ±1 で
あることに注意: χ(Cstar)·ε(u₁)·ε(u₂)·(−1)^{c+m} = ±1。）
m の表示 [Q<c]+[c+Q>d] は u_i の lift 定義
u₁ = Q−c+(q+1)[Q<c]、u₂ = d−c−Q+(q+1)[c+Q>d] から即時。

数値: q=5..23、768 エントリ全て 0 失敗。χ(Cstar) = +1 を全 7 素数で
観測（全称主張はしない）。

## §2 DISC-CHAR（proved; CORE の系）

行 a の接線条件 t_a = −t(τ_a)（disc law 0 ケース、K3174/K3183 proved。
t(τ_a) = t(d−τ_a) も数値 0 例外）と CORE（K3195: χ(T(c,Q)·Z̃(c,Q)) =
−χ(c*/2)）から、t_a + t(Q) = T(τ_a,Q) なので

**χ(t_a+t(Q)) = −χ(c*/2)·(−1)^{τ_a+m(τ_a,Q)}·χ(Cstar)·ε(u₁)·ε(u₂)**

（u₁ = (Q−τ_a) mod (q+1)、u₂ = (d−τ_a−Q) mod (q+1)、
m = [Q<τ_a]+[τ_a+Q>d]。t_a+t(Q) ≠ 0 の全 (a,Q) で成立。）
disc law の文字が全類で名前付き部品の積になった。

## §3 ε₁-matrix の明示化（computed, X2 0失敗）

disc law (−1)^{ε₁(a,Q)} = γ_q(−1)^Qχ(t_a+t(Q))（K3174/K3183 proved、
X2 で 0 失敗再検証）に §2 を代入すると

**(−1)^{ε₁(a,Q)} = −γ_q·χ(c*/2)·χ(Cstar)·(−1)^{Q+τ_a+m(a,Q)}
·ε(u₁)·ε(u₂)**

ε₁-matrix の (a,Q)-依存が完全に明示的になった（行は τ_a と
crossed/parity のみを通して寄与）。

## §4 COMP-CF（computed, 0/384）

K3195 §7 の組立残余: CPP-SEC（proved）+ EPS-XOR（C6）+ PAIR-UW
（K3194 proved-in-framework）を代入した後の T3 の非 rank-1 残りは

S(a,P) := (−1)^{m(c₂)+[crossed_a]}·(−chN·(−1)^{P+Q})^{ε₁(a,Q)}

（Q = sP、c₂ = 行 ra=ρ(a) の対 P の E-類、m(c) = [c+h ≥ ncls]、
crossed_a = [σ_a = swap]。転移符号は 1500z RHO-TRANSFER の
per-entry 検証形: sec は (−1)^{m+[crossed]}、接線は (−1)^{m+isB}）。

**COMP-CF: S(a,P) = (−1)^{[crossed_a]}·g(P)**（sec エントリ、0 失敗）

g(P) := γ^{ξ(P)}(−1)^P u[P] / (chN·C_q·(−1)^Q·(−1)^{[Q>d]}·u[P]^{ξ(P)})
（対のみ）。行因子は crossed/parallel 指示子そのもの
（= (−1)^{cls(Y_{σ(2)}^a)+1+cls(Y₁^a)}: crossed は 2cls(Y₁) 偶、
parallel は cls(Y₁)+cls(Y₂) ≡ d 奇、から (−1)^{[crossed]}）。

rank-1 検証: sec のみの四隅一貫性（接線エントリを混ぜない）で
q=23 まで 5940 四隅 0 失敗。当初の混入テスト（接線列を含む四隅）は
偽の失敗を与えた——sec 列と接線列は別構造。

u 規約の確認: このキットでは u[P]·u[sP] = chN·(−1)^{P+sP} と
(−1)^{ξ(P)} が**ともに**成立（0 失敗）——2 つの規約は
chN·(−1)^{P+sP} = (−1)^{ξ(P)} で一致する。

## §5 TAN-CF（computed, 0/51）

接線列（Q = τ_a、P = τ_{ra}、ehat = (P+h) mod ncls）:
転移形 T3 = chN·(−1)^{m(P)+isB}·χ(κ₁)·v̂_a(τ_a)·v̂_a(ehat) から

**TAN-CF: v̂_a(τ_a)·v̂_a(ehat) = (−1)^{cls(Y_{σ(2)}^a)+1}·γ^{ξ(P)}
·(−1)^P·u[P]·chN·(−1)^{m(P)+isB}**

（51 接線エントリ全て 0 失敗。ehat ∈ {τ_a, d−τ_a} 両方が出現し、
CPP-SEC の素朴な接線対への拡張は半分失敗する——接線列は
v̂ = δ の接線符号構造で独自の閉形式を持つ。）

## §6 組立の全体像（computed; T3-CF の証明負担の最終分解）

T3(a,P) = χ(κ₁)·chN·sign_tf·[a側 v̂ 積]·u[Q]^{ε₁}u[P]^{ε₂}
（RHO-TRANSFER、per-entry 検証済み、本体書き下ろしは残課題）。

- **sec 列**: CPP-SEC（K3195 proved）+ PAIR-UW（K3194
  proved-in-framework）+ EPS-XOR（C6 computed）+ COMP-CF（本項目
  computed）の合成で T3-CF と一致（B1 per-entry 0 失敗）。
- **接線列**: TAN-CF（本項目 computed）で T3-CF と一致（TC 0 失敗）。

**T3-CF の残る証明負担は**: (1) RHO-TRANSFER 本体の書き下ろし
（per-entry 検証済み・構成要素は全て proved 框内事実）、(2) EPS-XOR
の証明、(3) COMP-CF の証明、(4) TAN-CF の証明。
(3) は §3 の ε₁ 明示形と転移符号の m(c₂) の場合分れで閉じる見込み
（両者とも ZT-CHAR で明示化済み）。

## §7 エピステミック区分

| 主張 | 区分 |
|---|---|
| ZT-CHAR χ(Z̃) = (−1)^{c+m}χ(Cstar)ε(u₁)ε(u₂) | proved（§1、数値 0/768） |
| DISC-CHAR χ(t_a+t(Q)) 明示形 | proved（CORE の系、§2） |
| ε₁-matrix 明示形（§3） | proved（disc law + §2 の合成） |
| χ(Cstar) = +1 | computed（7素数、全称主張しない） |
| COMP-CF S = (−1)^{[crossed]}·g(P) | computed（0/384 + rank-1 四隅 0 失敗） |
| TAN-CF 接線列閉形式 | computed（0/51） |
| sec 列 T3-CF 組立 | computed（B1 0 失敗; 要素は proved/p-i-f） |
| 接線列 T3-CF 組立 | computed（TC 0 失敗） |
| T3-CF 全体 | computed（K3193 435/435）+ 組立の全列が本項目で computed 閉包 |

## §8 教訓

1. rank-1 検証は四隅の**全てが同種エントリ**（sec のみ）であること
   を確認してから。接線列を混ぜた四隅は偽失敗を出す
   （A-S の最初の失敗はこの混入が原因）。
2. u の正規化規約がキット間で異なり得る（K3193 は chN(−1)^{P+sP}、
   1100z は (−1)^{ξ}）——今回両者が一致することを確認してから
   使った。規約の確認は数値で即座にできる。
3. σ(2) の index マップ（crossed → 1、parallel → 2）を逆にすると
   A-T が全壊する。デバッグは部位ごと（D1: E[a][Q] 側、D2: 転移側）
   に分ければ 1 回で特定できる。
