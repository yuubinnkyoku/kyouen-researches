# 1550z COMP-RANK: 組立残余 COMP-CF の rank-1 構造の全称証明と G-EQ の分解

1445z 第2成果 K3196 (CPP-ASSEMBLY) が computed とした COMP-CF
（組立残余 S(a,P) = (−1)^{[crossed_a]}·g(P)）のうち、**rank-1 構造
（行因子が crossed/parallel 指示子そのもの、対因子が pair-only）を
proved に昇格**し、残る g(P) 同定を2つの独立な pair-level スカラー
主張（HALF-NEG・U-CF）に分解した。記号は K3195/K3196 キットに準ずる。

## §0 定義と主結果

- sec エントリ (a,P): 行 a・対代表 P で Q := s(P) = s_map(P) ≠ τ_a。
  T1c の系1（K3183 proved）により、sec エントリでは必ず P ≠ τ_{ρa}
  （検証 SEC 0 失敗; s_map は対代表上対合、検証 SINV 0 失敗）。
- 組立残余（K3196 §4）:
  S(a,P) := (−1)^{m(c₂)+[crossed_a]}·(−chN·(−1)^{P+Q})^{ε₁(a,Q)}
  c₂ = c₂(ρa,P)（行 ρa での対 P の E-類）、m(c) := [c+h ≥ ncls] = [c ≥ h]、
  crossed_a = [σ_a = swap]、ε₁(a,Q) = [行 a での対 Q の E-類 = (d−Q)%ncls]。
- X(a,P) := S(a,P)·(−1)^{[crossed_a]} = (−1)^{m(c₂)}·(−chN(−1)^{P+Q})^{ε₁}。

**主結果 (COMP-RANK, proved)**: 全ての奇素数 q の norm model で、
全 sec エントリにおいて

**S(a,P) = (−1)^{[crossed_a]}·X(P),  X(P) := −(−1)^{[(d−Q)%ncls ≥ h]}**

（X は対のみに依存）。証明 = T1c（K3183 proved）+ WRAP 補題（§2）+
PAIR-EQ（§3）。d 奇数は K3177 proved（独立的な1行再証明 §1）。

## §1 d 奇数（K3177 proved の独立再証明、1行）

τ^{q²} = −τ（模型の定義）なので τ² ∈ K* = ⟨g2⟩ に対し
χ_{K*}(τ²) = (τ²)^{(q²−1)/2} = τ^{q²−1} = −1。
ゆえに dlog_{g2}(τ²) は奇数、d = dlog_{g2}(τ²) mod (q+1) も
q+1 偶より奇数。∎（K3177 の NEG バンドルによる既証明と同等。）

## §2 WRAP 補題（proved）

T1c（K3183 proved）: P ≠ τ_{ρa} に対し c₂(ρa,P) ≡ ec1(a,Q) + h
(mod ncls)。ec1(a,Q) := 行 a での対 Q の外隙類 = Q（ε₁=1 のとき）
または (d−Q)%ncls（ε₁=0 のとき）。2h = ncls なので

c₂ + h = ec1 + 2h − ncls·[ec1+h ≥ ncls] = ec1 + ncls·(1−[ec1+h ≥ ncls])

より m(c₂) = [c₂+h ≥ ncls] = 1 − m(ec1)。ゆえに

- ε₁(a,Q) = 0（ec1 = (d−Q)%ncls =: Q*）:
  X(a,P) = (−1)^{1−[Q*≥h]} = **X₀(P) := −(−1)^{[Q*≥h]}**
- ε₁(a,Q) = 1（ec1 = Q）:
  X(a,P) = −(−1)^{[Q≥h]}·(−chN·(−1)^{P+Q}) = **X₁(P) := (−1)^{[Q≥h]}·chN·(−1)^{P+Q}**

X₀, X₁ はともに対のみに依存。検証 W1: q=5..23 全 sec エントリで
X(a,P) ∈ {X₀(P), X₁(P)}（ε₁ で場合分け）0 失敗。

## §3 PAIR-EQ（proved; 純粋算術 + d 奇数）

**X₀(P) = X₁(P)** ⟺ chN·(−1)^{P+Q+1+[Q≥h]+[Q*≥h]} = 1
（chN = χ(−1) = (−1)^{(q−1)/2}、h = (q+1)/2）。

証明: chN = (−1)^{(q−1)/2} = (−1)^{h−1} なので、主張は

**LHS(P) := P+Q+1+[Q≥h]+[Q*≥h] ≡ h−1 (mod 2)**

と同値。対代表は d 奇数より不動点なしで
P ∈ [0,(d−1)/2] ∪ [d+1,(d+2h−1)/2]（総数 h）。Q = pair_of[(P+h)%ncls]。
5 分岐の場合分け（各分岐で Q, Q*, 指示子を陽に計算する）:

- **1a** P = k ≤ d−h（d ≥ h のとき存在）: u = k+h ≤ d、
  ρ(u) = d−k−h < u（2k+2h > d）より Q = d−k−h、Q* = k+h。
  [Q≥h] = [k ≤ d−2h] = 0、[Q*≥h] = 1。
  LHS = k+(d−k−h)+1+0+1 = d−h+2 ≡ h−1 ⟺ d+3 ≡ 0 (mod 2) ✓（d 奇）。
- **1b** d−h < k ≤ (d−1)/2: u = k+h > d、ρ(u) = d−k+h、
  2k ≤ d より Q = k+h、Q* = d−k+h。
  [Q≥h] = 1、[Q*≥h] = [d ≥ k] = 1。
  LHS = k+(k+h)+1+1+1 = 2k+h+3 ≡ h+1 ≡ h−1 (mod 2) ✓。
- **2i** P = d+1+j < h（j ≤ h−d−2）: u = P+h、ρ(u) = h−1−j < u
  より Q = h−1−j、Q* = d+h+1+j。
  [Q≥h] = 0、[Q*≥h] = 1。
  LHS = (d+1+j)+(h−1−j)+1+0+1 = d+h+2 ≡ h−1 ⟺ d+2 ≡ 1 (mod 2) ✓。
- **2ii-a** P = d+1+j ≥ h、j ≤ h−(d+1)/2−1:
  u = P−h = d+1+j−h ≤ d、ρ(u) = h−1−j、d+2+2j ≤ 2h より
  Q = u = d+1+j−h、Q* = h−1−j。
  [Q≥h] = [d+1+j ≥ 2h] = 0、[Q*≥h] = 0。
  LHS = (d+1+j)+(d+1+j−h)+1 = 2d+2j+3−h ≡ 1+h ≡ h−1 (mod 2) ✓
  （−h ≡ h、2d+2j+3 奇）。
- **2ii-b** j ≥ h−(d+1)/2: j < (2h−d−1)/2 = h−(d+1)/2 と矛盾し
  **空**（境界 j = h−d−1 は d ≤ h−1 を要求し、2ii-a に含まれる）。

全分岐で LHS ≡ h−1。∎

機械検証: probe_pairq_arith.py が全 q ≤ 47・全奇数 d・全対で
0 失敗（q=5..47、588+ 対、d 偶のときのみ失敗——d 奇数が本質）。
検証 P1: 模型の d で q=5..23 全対 0 失敗。

## §4 COMP-RANK（proved; 主結果の証明）

sec エントリでは P ≠ τ_{ρa}（T1c 系1）なので §2 が適用でき、
X(a,P) = X₀(P)（ε₁=0）または X₁(P)（ε₁=1）。§3 により X₀ = X₁。
ゆえに X(a,P) = X₀(P) =: X(P) は対のみの量で、

S(a,P) = (−1)^{[crossed_a]}·X(P),  X(P) = −(−1)^{[(d−s(P))%ncls ≥ h]}。∎

これが K3196 COMP-CF の rank-1 主張（行因子 (−1)^{[crossed_a]}、
対因子 pair-only）の全称証明。対因子の明示形 X(P) も新規。
検証 R1: q=5..23 全 sec エントリ（6+12+30+42+72+90+132 = 384）0 失敗。

## §5 XIMATCH（proved; 算術）

ξ(P) = [Q ≡ P+h (mod ncls)]（K3181/K3183 proved 閉形式; 検証 XICF
0 失敗）とする。**ξ(P) = 1 のとき [Q≥h] = [Q>d]**。

証明: ξ=1 ⟺ (P+h)%ncls < (d−P−h)%ncls、かつ Q = (P+h)%ncls。
- P < h: Q = P+h ≥ h なので [Q≥h]=1 を示すには Q > d。
  P+h ≤ d なら ρ(u) = d−P−h < u（2P+2h > d）で ξ=0。ゆえに ξ=1 ⟹
  P+h > d ⟹ Q > d ✓。
- P ≥ h: Q = P−h < h なので [Q≥h]=0。ξ=1 ⟺ P−h < d−P+h ⟺
  P < d/2+h ⟹ Q = P−h < d/2 ≤ d ✓。∎

検証 M1: q=7..23 の全 ξ=1 対で 0 失敗（q=5 は ξ=1 対なし）。
probe_x1_const.py: 全 q ≤ 47・全奇数 d で ξ=1 集合が空でない限り
(−1)^{1+[Q≥h]+[Q>d]} ≡ −1（0 例外）。

## §6 G-EQ の分解（g(P) = X(P) ⟺ HALF-NEG + U-CF）

K3196 の g(P) = γ_q^{ξ(P)}(−1)^P u[P] / (chN·C_q·(−1)^Q·(−1)^{[Q>d]}·u[P]^{ξ(P)})、
C_q = −γ_q·χ(c*/2)。g(P) = X₀(P) は

**γ_q^{ξ(P)}·(−1)^P·u[P]^{1−ξ(P)} = (−1)^{[Q*≥h]}·chN·γ_q·χ(c*/2)·(−1)^{Q+[Q>d]}**

と同値。ξ で場合分け:

- **ξ=1 分岐**: γ_q が両辺で消え、PAIR-EQ（§3）で (−1)^{P+Q+[Q*≥h]} を
  置き換えると、XIMATCH（§5）により
  **⟺ χ(c*/2) = −1（HALF-NEG）** に帰着。
- **ξ=0 分岐**: **⟺ u[P] = (−1)^{[Q*≥h]+P+Q+[Q>d]}·chN·γ_q·χ(c*/2)
  （U-CF、ξ=0 対上の閉形式）** に帰着。

検証 G1: ξ=1 対で前者 0 失敗（q=7..23）。検証 U0: ξ=0 対で後者
0 失敗（q=5..23）。**U-CF は ξ=1 対では意図的に成立しない**
（probe_ucf.py: 失敗は全て ξ=1 対。ξ=1 対では u[P] はこの式を
与えない——G-EQ の ξ=1 分岐に u[P] は現れないため矛盾しない）。

HALF-NEG の数値: χ(c*/2) = −1 を q=7..23 で観測（q=5 は +1 だが
ξ=1 対が空 [d = ncls−1] なので G-EQ は χ(c*/2) に制約を課さない）。
c* = m₂·g2^{−d} = η^{k+1}（η = g2^{q+1}、k = (dlog_{g2}(τ²)−d)/(q+1)）
なので χ(c*/2) = χ(η)^{k+1}·χ(2) であり、k の構造決定が証明鍵。

## §7 エピステミック区分

| 主張 | 区分 |
|---|---|
| d 奇数 | proved（K3177; §1 の独立1行証明） |
| T1c c₂ ≡ ec1+h | proved（K3183） |
| ξ(P) = [Q ≡ P+h] | proved（K3181 閉形式、再検証 XICF 0） |
| WRAP m(c₂) = 1−m(ec1) | proved（§2、算術） |
| PAIR-EQ X₀ = X₁ | proved（§3、算術+d奇数; 全奇数d全対 q≤47 でも機械検証） |
| **COMP-RANK S = (−1)^{crossed}·X(P)** | **proved（§4、T1c+WRAP+PAIR-EQ の合成; R1 0/384）** |
| XIMATCH（ξ=1 で [Q≥h]=[Q>d]） | proved（§5、算術; M1 0 失敗） |
| G-EQ ⟺ HALF-NEG + U-CF | proved（§6、PAIR-EQ+XIMATCH による帰着） |
| HALF-NEG χ(c*/2) = −1 | computed（q=7..23; q=5 は ξ=1 空で非適用） |
| U-CF（ξ=0 対での u[P] 閉形式） | computed（0 失敗 q=5..23; ξ=1 対では非成立） |
| g(P) = X(P)（COMP-CF 全体） | computed（HALF-NEG + U-CF が残る） |

## §8 T3-CF の残る証明負担（本成果後）

sec 列: RHO-TRANSFER 書き下ろし（K3181 derived、原料 proved）+
**HALF-NEG** + **U-CF**（ともに pair-level スカラー）。接線列:
TAN-CF の証明。K3196 時点の「COMP-CF の証明（行列 rank-1 主張）」は
rank-1 部分が proved となり、残るは2つのスカラー同定のみ。

## §9 教訓

1. **argv スライスの erratum**: 出版済み assembly キットの
   verify_assembly.py が `sys.argv[1:7]` を使っており、README の
   再現コマンド（7素数指定）では q=23 が黙って落ちる（outputs は
   前セッションで全7素数分生成済みなので内容は正しい）。本
   コミットで `sys.argv[1:]` に修正し MANIFEST-sha256 を更新した。
   「検証器は指定された引数を全部消費するか」を確認すべき。
2. 行列 rank-1 主張は、T1c のような既証明の転移定理で「行依存が
   場合分けの候補値に落ちる」ことを示し、候補間の一致（PAIR-EQ）を
   純粋算術の場合分けで閉じる、という2段階できれいに証明できた。
3. 全奇数 d に対する総当たり（q ≤ 47）は、場合分け証明の実装
   ミスを即座に露見させる（§3 の 1b 分岐で最初 LHS を h と誤記
   していたが、正しくは h±1 の偶差で同じ結論）。
