# NOTES.md - Row_3 master classification theorem: proof reconstruction + independent xcheck

## 0. Provenance

- 2026-12-29 08:30:51Z, the 0915z fast lane published the kit
  `research/experiments/row3-master-0915z-20261229/` (commit ebd78fa6) whose
  message claims "K3766: universal third-row (c=3) master classification
  theorem ... + K3767: Row_4 all-sigma conjecture census 592 comps".
- The lane died before publishing: the K3766/K3767 knowledge items, its log,
  and the kit's NOTES.md (sha256 1614c1e0..., listed in the kit MANIFEST but
  absent from the repo) were lost with its session. The PROOF was therefore
  never on main; this kit reconstructs it from scratch (section 3).
- Provenance of verify_row3.py (resolved this session, ~10:00Z): the ON-MAIN
  revision (git blob 5c1631fa..., 7515 bytes, fetched byte-exactly via
  raw.githubusercontent.com HTTP) contains 'hin(mx, rem)' (undefined), calls
  to LAW_ORIG with only LAWORIG defined, a call to mut_k3b with only mut_k6
  defined, and ONE INVALID-UTF-8 byte inside the final f-string. It therefore
  CANNOT run (SyntaxError at parse; NameErrors besides) and cannot be the
  revision that produced the byte-exact ALL-PASS output/verify_row3.txt
  (git blob 46031e0d...), nor the MANIFEST-pinned original (sha256
  c9573837...): the corruption entered between the 0915z lane's run and its
  push (push channel or post-run edit). The GitHub app text channel adds
  its OWN artifacts on top (it mis-decodes the invalid byte as 0x1d, and the
  pre-wave assembled copy in published/ has a chunk-join newline inside
  'random.seed(202612_29)') - these two are channel/assembly artifacts and
  are NOT claims about the on-main file. Operational lesson: pushed text
  content can be corrupted in transit; verify pushes via git blob SHA.
- This kit (0910z lane, session start 09:09Z) closes the gap: the law was
  re-implemented from the published docstring statement only (law_mine.py),
  the engines re-implemented independently (engine_mine.py,
  rowengine_mine.py), the pinned kit files hash-verified (X0), and the
  theorem PROOF reconstructed from scratch below. An env-reset wave
  (~09:40Z) wiped the first local attempt; all layers were re-run after
  recovery (output/verify_row3_xcheck.txt is the post-recovery run).

## 1. Theorem (Row_3 master classification, universal)

Pinned engine model 447f639d semantics. For every composition X (s>=1
stones, k parts, n = max(X), B = s+k-1, sigma = s mod 2, t = 2n - B):

Row_3(X, y) = H(y + B - 3, X, y) for all y >= 0 equals:

- k=1, X=(n):  n>=4: P(n)  [= P(t), since t=n];  (1,): [1,1,0,2,1,...];
  (2,): [0,0,2,0,...];  (3,): [0,2,0,2,1,...]
- k=2, X=(a,b), a>=b, t=a-b-1:
  t>=3: P(t);  t==2: [2, 1-sigma, 2, sigma, sigma, ...];
  t==1: [sigma, 2, sigma, sigma, ...];  t<=0, X!=(1,1): all-sigma;
  (1,1): [0, 2, 0, 0, ...]
- k>=3, X!=(1,1,1): P(t+2)   [P(tau<0) := all-sigma]
- (1,1,1): P(1)

where P(tau,sigma,.): tau<0 -> constant sigma; tau>=0 -> 1-sigma for y<tau,
2 at y=tau, sigma for y>tau.

## 2. Setup (c-invariance and child taxonomy)

Row_c(X,y) = H(y+B(X)-c, X, y). Under the engine moves (c = B-w invariant):
R = y+B-c = 0 -> 0; stone child (x>=2): Row_c(Xs, y) with B-1;
removal child (x==1): Row_c(Xr, y+1) with B-2; toggle: 1 ^ Row_c(X, y-1).
All children have s-1 stones, so the row recursion is well-founded on
(s, -y) lex, and the induction below is strong on s with an inner
induction on y (toggle). sigma_c = 1-sigma for every child.

Child taxonomy (n = max(X)):
- U (unique-max stone): stones the unique pile of value n (n>=2).
  t_c = t-1, k_c = k.
- D (other stone): stone on a duplicated max (child max stays n) or on a
  non-max pile x with 2<=x<n. t_c = t+1, k_c = k.
- R (removal): a pile of value 1 is dropped. k_c = k-1, t_c = t+2,
  evaluated at y+1.

IH child laws (k_c>=3 branch, X_c != (1,1,1)): Row_3(child) = P(t_c+2):
- U-child: threshold tau_U = t+1: y<t+1: sigma; y=t+1: 2; y>t+1: 1-sigma.
- D-child: tau_D = t+3: y<t+3: sigma; y=t+3: 2; y>t+3: 1-sigma.
- R-child: tau = t+4 at y+1: y<t+3: sigma; y=t+3: 2; y>t+3: 1-sigma.
  (D and R contribute identical value patterns; only U differs.)
k=2 children use their own 5-branch law with t_Y = a-b-1; k=1 children use
the k=1 law. Toggle of a claimed value v contributes 1^v, in particular
1^sigma = 1-sigma, 1^(1-sigma) = sigma, 1^2 = 3.

Base R=0 cells: k>=3 -> B>=5 so R = y+B-3 >= 2 (never 0). k=2: only
X=(1,1), y=0 -> 0 (matches its law). k=1: (1,) y=2, (2,) y=1, (3,) y=0
-> 0 (match the specials). The empty composition is 0 everywhere
(engine: no piles, toggle chain to z=0).

## 3. Proof

### 3.1 k=1

(1,): removal child () -> 0; toggle only. y=0: S={0} -> 1; y=1: {0,1^1=0}
-> 1; y=2: R=0 -> 0; y=3: {0, 1^0=1} -> 2; y=4: {0, 1^2=3} -> 1; y>=5:
{0, 1^1=0} -> 1. Gives [1,1,0,2,1,1,...].
(2,): stone child (1,). y=0: {1} -> 0; y=1: R=0 -> 0; y=2: {0, 1^0=1}
-> 2; y=3: {2, 1^2=3} -> 0; y>=4: {1, 1^0=1} -> 0. Gives [0,0,2,0,0,...].
(3,): stone child (2,); option sets (machine-printed, X3/X4/X5 confirm
  the law): y=0: R=0 -> 0; y=1: {0, 1} -> 2; y=2: {2, 3} -> 0;
  y=3: {0, 1} -> 2; y=4: {0, 3} -> 1; y>=5: {0, 0} -> 1.
  Gives [0,2,0,2,1,1,...].
(4,): child (3,) special [0,2,0,2,1,...], sigma=0:
y=0: {0} -> 1; y=1: {2} -> 0; y=2: {0, 1^1=0} -> 1; y=3: {2, 1^1=0}
-> 1; y=4: {1, 1^1=0} -> 2; y=5: {1, 1^2=3} -> 0; y>=6: {1, 1^0=1} -> 0.
Gives P(4, 0).
(n,) n>=5: child (n-1) >= 4 is P(n-1, 1-sigma): y<n-1: sigma; y=n-1: 2;
y>=n: 1-sigma. Then:
- y<n-1: S={sigma, sigma} -> 1-sigma
- y=n-1: S={2, sigma} -> 1-sigma
- y=n: S={1-sigma, sigma} -> 2
- y>n: S={1-sigma, 1-sigma} -> sigma
which is exactly P(n, sigma). Inner toggle uses claim(y-1) (inner IH). []

### 3.2 k=2 (X=(a,b), a>=b, t=a-b-1; note t>=-1 always since a>=b)

t>=3 (a>=b+4; unique max):
- b>=2, t>=4: U=(a-1,b): t_c=t-1>=3 -> P(t-1): y<t-1: sigma; y=t-1: 2;
  y>=t: 1-sigma. D=(a,b-1): t_c=t+1 -> P(t+1): y<t+1: sigma; y=t+1: 2;
  y>=t+2: 1-sigma. Toggle.
  y<=t-2: {sigma,sigma,sigma} -> 1-sigma; y=t-1: {2,sigma,sigma} -> 1-sigma;
  y=t: {1-sigma,sigma,sigma} -> 2; y=t+1: {1-sigma,2,3} -> sigma;
  y>=t+2: {1-sigma} -> sigma. = P(t). []
- b>=2, t==3: U-child t_c=2 uses the t==2 special [2, 1-sigma_c, 2,
  sigma_c, ...] = [2, sigma, 2, 1-sigma, ...] (sigma_c=1-sigma). Direct
  cell check (witness (7,3) in session): S(0)={2, sigma} -> 1-sigma;
  S(1)={sigma, sigma, sigma} -> 1-sigma; S(2)={2, sigma, sigma} -> 1-sigma;
  S(3)={1-sigma, sigma, sigma} -> 2; S(4)={1-sigma, 2, 3} -> sigma;
  S(5+)={1-sigma} -> sigma. = P(3). []
- b==1, t>=4: U=(a-1,1): P(t-1) as above. R=(a,): k=1 child P(a)=P(t+2,
  sigma_c) at y+1: y<t+1: sigma; y=t+1: 2; y>=t+2: 1-sigma.
  y<=t-2: {sigma,sigma,sigma} -> 1-sigma; y=t-1: {2,sigma,sigma} -> 1-sigma;
  y=t: {1-sigma,sigma,sigma} -> 2; y=t+1: {1-sigma,2,3} -> sigma;
  y>=t+2: {1-sigma} -> sigma. = P(t). []
- b==1, t==3 (X=(5,1)): U-child (4,1): t_c=2 special [2, sigma, 2,
  1-sigma, ...]. R-child (5,): P(5) at y+1: y<=3: sigma... direct cells
  (witness (5,1), sigma=0): S(0)={2,0}->{0,2}->1; S(1)={0,0,0}->1;
  S(2)={2,0,0}->1; S(3)={1-sigma=1, 0, 0}->{0,1}->2; S(4)={1,2,3}->0;
  S(5+)={1,1,1}->0. = P(3, 0). []
t==2 (a=b+3):
- b>=2 (witness (6,3), sigma=1): U-child t_c=1 special [sigma_c, 2,
  sigma_c, ...] = [0, 2, 0, ...]. D-child t_c=3: P(3, sigma_c).
  S(0)={0, 1-sigma_c=sigma=... } direct: S(0)={0,1}->{0,1}->2;
  S(1)={2,1,3}->{1,2,3}->0; S(2)={0,1,1}->{0,1}->2; S(3)={0,2,3}->{0,2,3}->1;
  S(4+)={0,0,0}->1. = [2, 0, 2, 1, 1, ...] = [2, 1-sigma, 2, sigma, ...]. []
- b==1 (X=(4,1), sigma=1): U-child (3,1): t_c=1 special [sigma_c, 2,
  sigma_c...] with sigma_c=0: [0,2,0,...]. R-child (4,): P(4, 0) at y+1:
  y<=2: 1=sigma; y=3: 2; y>=4: 0=1-sigma.
  S(0)={0,1}->{0,1}->2; S(1)={2,1,3}->0; S(2)={0,1,1}->2; S(3)={0,2,3}->1;
  S(4+)={0,0,0}->1. = [2, 0, 2, 1, ...]. []
t==1 (a=b+2):
- b>=2 (witness (5,3), sigma=0): U-child t_c=0: all-sigma_c=1. D-child
  t_c=2 special [2, 1-sigma_c, 2, sigma_c, ...] with sigma_c=1: [2,0,2,1,...].
  S(0)={1,2}->0; S(1)={1,0,1}->{0,1}->2; S(2)={1,2,3}->{1,2,3}->0;
  S(3+)={1,1,1}->0. = [0, 2, 0, 0, ...] = [sigma, 2, sigma, ...]. []
- b==1 (X=(3,1), sigma=0): U-child (2,1): t_c=0: all-sigma_c=1. R-child
  (3,): special [0,2,0,2,1,...] at y+1: y=0->2, y=1->0, y=2->2, y=3->1,
  y>=3->1.
  S(0)={1,2}->0; S(1)={1,0,1}->2; S(2)={1,2,3}->0; S(3+)={1,1,1}->0. []
t==0 (a=b+1, sigma=1):
- b>=2 (witness (4,3)): U-child (b,b): t_c=-1: all-sigma_c=0. D-child
  (b+1,b-1): t_c=1 special [sigma_c, 2, sigma_c, ...] with sigma_c=0:
  [0,2,0,...].
  S(0)={0,0}->1; S(1)={0,2,0}->{0,2}->1; S(2+)={0,0,0}->1. all-sigma. []
- b==1 (X=(2,1)): U-child (1,1): [0,2,0,0,...]. R-child (2,): [0,0,2,0,...]
  at y+1: y=0->0, y=1->2, y>=2->0.
  S(0)={0,0}->1; S(1)={2,2,0}->{0,2}->1; S(2+)={0,0,0}->1. all-sigma. []
t==-1 (a=b>=2): single stone child (b,b-1): t_c=0: all-sigma_c=1 (sigma=0).
  S(y)={1, 1^0=1}={1} -> 0 = sigma. all-sigma. []
(1,1): B=3, R=y: y=0: R=0 -> 0. y>=1: removal child (1,) at y+1, toggle.
  y=1: {[1,1,0,2,1,...][2]=0, 1^0=1} -> 2; y=2: {[...][3]=2, 1^2=3} -> 0;
  y=3: {[...][4]=1, 1^0=1} -> 0; y>=3: {1,1} -> 0. = [0,2,0,0,...]. []

### 3.3 k=3

(a) X=(n,m,1), n>m>=2 (t=n-m-3; t>=-3, t=-3 iff n=m):
- t>=1: U=(n-1,m,1): tau=t+1. D=(n,m-1,1): tau=t+3 (also when m=2:
  child (n,1,1), still k>=3 branch). R=(n,m): k_c=2, t_Y=t+2>=3 ->
  P(t+2, sigma_c) at y: y<t+2: sigma; y=t+2: 2; y>=t+3: 1-sigma
  (evaluated at y+1: y<t+1: sigma; y=t+1: 2; y>=t+2: 1-sigma).
  y<=t: {sigma,sigma,sigma,sigma} -> 1-sigma; y=t+1: {2, sigma, 2, sigma}
  -> 1-sigma; y=t+2: {1-sigma, sigma, 1-sigma, sigma} -> 2;
  y=t+3: {1-sigma, 2, 1-sigma, 3} -> sigma; y>=t+4: {1-sigma} -> sigma.
  = P(t+2). []
- t=0 (witness (7,4,1), sigma=0): U-child t_c=-1: P(1, sigma_c=1):
  [0,2,1,1,...]. D-child t_c=1: P(3, 1): y<3: 0; y=3: 2; y>=4: 1.
  R-child (7,4): t_Y=2 special [2, 1-sigma_c, 2, sigma_c, ...] with
  sigma_c=1: [2,0,2,1,...] at y+1: y=0->0; y=1->2; y>=2->1.
  S(0)={0,0,0}->1; S(1)={2,0,2,0}->{0,2}->1; S(2)={1,0,1,0}->{0,1}->2;
  S(3)={1,2,1,3}->{1,2,3}->0; S(4+)={1,1,1,1}->{1}->0=sigma. = P(2, 0). []
- t=-1 (witness (6,4,1), sigma=0): U-child t_c=-2: P(0, 1): [2,1,1,...].
  D-child t_c=0: P(2, 1): y<2: 0; y=2: 2; y>=3: 1. R-child (6,4):
  t_Y=1 special [sigma_c, 2, sigma_c, ...] with sigma_c=1: [1,2,1,1,...]
  at y+1: y=0->2; y>=1->1.
  S(0)={2,0,2}->{0,2}->1; S(1)={1,0,1,0}->{0,1}->2; S(2)={1,2,1,3}->0;
  S(3+)={1,1,1,1}->0. = P(1, 0). []
- t=-2 (witness (5,4,1), sigma=0): U-child t_c=-3: all-sigma_c=1.
  D-child t_c=-1: P(1, 1): [0,2,1,...]. R-child (5,4): t_Y=0: all-sigma_c=1.
  S(0)={1,0,1}->{0,1}->2; S(1)={1,2,1,3}->{1,2,3}->0; S(2+)={1,1,1,1}->0.
  = P(0, 0). []
(b) X=(n,n,1) (dup max, t=-3, sigma=1): D=(n,n-1,1): t_c=-2: P(0,
  sigma_c=0): [2, 0, 0, ...]. R=(n,n): t_Y=-1: all-sigma_c=0.
  S(0)={2, 0}->{0,2}->1=sigma; S(y>=1)={0,0,0}->1. all-sigma. []
(c) X=(n,1,1), n>=2 (t=n-4):
- n=2 (t=-2, sigma=0): U-child (1,1,1): P(1, 1): [0,2,1,1,...].
  R-child (2,1): t_Y=0: all-sigma_c=1.
  S(0)={0,1}->{0,1}->2; S(1)={2,1,3}->{1,2,3}->0; S(2+)={1,1,1}->0.
  = P(0, 0). []
- n=3 (t=-1, sigma=1): U-child (2,1,1): t_c=-2: P(0, 0): [2,0,0,...].
  R-child (3,1): t_Y=1 special [sigma_c, 2, sigma_c, ...] with
  sigma_c=0: [0,2,0,0,...] at y+1: y=0->2; y>=1->0.
  S(0)={2,2}->{2}->0; S(1)={0,0,1^0=1}->{0,1}->2; S(2)={0,0,3}->{0,3}->1;
  S(3+)={0,0,0}->1. = P(1, 1). []
- n=4 (t=0, sigma=0): U-child (3,1,1): t_c=-1: P(1, 1): [0,2,1,1,...].
  R-child (4,1): t_Y=2 special [2, 1-sigma_c, 2, sigma_c, ...] with
  sigma_c=1: [2,0,2,1,...] at y+1: y=0->0; y=1->2; y>=2->1.
  S(0)={0,0}->1; S(1)={2,2,0}->{0,2}->1; S(2)={1,1,1^1=0}->{0,1}->2;
  S(3)={1,1,3}->{1,3}->0; S(4+)={1,1,1}->0. = P(2, 0). []
- n>=5 (t>=1): U-child (n-1,1,1): k_c=3, tau=t+1. R-child (n,1):
  t_Y=t+2>=3: P(t+2, sigma_c) at y+1: y<t+1: sigma; y=t+1: 2; y>=t+2:
  1-sigma.
  y<=t: {sigma, sigma, sigma} -> 1-sigma; y=t+1: {2, 2, sigma} -> 1-sigma;
  y=t+2: {1-sigma, 1-sigma, sigma} -> 2; y=t+3: {1-sigma, 1-sigma, 3}
  -> sigma; y>=t+4: {1-sigma} -> sigma. = P(t+2). []
(d) k=3, all piles >=2:
- unique max (n>m>=l>=2): children U (tau=t+1), D (tau=t+3), toggle
  (same table as k>=4 case (UD) below). = P(t+2). []
- dup max (n=n>=l>=2): t=-l-2<=-4. D-children: t_c=t+1<=-3 ->
  threshold t_c+2<=-1 -> all-sigma_c -> 1-sigma. Toggle 1^sigma.
  S={1-sigma} -> sigma. all-sigma. []
(1,1,1): removals only -> (1,1): [0,2,0,0,...] at y+1; toggle.
  y=0: {2}->0; y=1: {0, 1^0=1}->{0,1}->2; y=2: {0, 1^2=3}->{0,3}->1;
  y>=3: {0, 1^1=0}->1. = P(1, 1). []

### 3.4 k>=4

All children have k_c>=3 (R: k-1>=3), so IH = P(t_c+2) except the single
comp X=(1,1,1,1) whose R-child is (1,1,1):
- (1,1,1,1) (t=-5, sigma=0): R-child (1,1,1): P(1, 1): [0,2,1,1,...] at
  y+1: y=0->2; y>=1->1. S(0)={2}->0; S(y>=1)={1, 1^0=1}->{1}->0.
  all-sigma. []
For X != (1,1,1,1), by child presence (U exists iff unique max n>=2;
D exists iff dup max or a non-max pile >=2; R exists iff a 1 is present):
- (U,D,R) or (U,D) or (U,R): U tau=t+1; D/R pattern tau=t+3 (R at y+1);
  toggle. Region table (t>=-2):
  y<=t: {sigma} -> 1-sigma; y=t+1: {2, sigma} -> 1-sigma;
  y=t+2: {1-sigma, sigma} -> 2; y=t+3: {1-sigma, 2, 3} -> sigma;
  y>=t+4: {1-sigma} -> sigma. = P(t+2).
  For t<=-3 (all-sigma claim): all child thresholds <= 0; at (t=-3, y=0)
  D and R sit exactly on their thresholds: S={1-sigma (U), 2, 2}
  -> mex = sigma; all other cells S={1-sigma} -> sigma. []
- (D,R) without U: either dup max (then t <= 3-2k <= -5: D,R always in
  tails) or all-ones (n=1, t=3-2k<=-5). S={1-sigma, 1-sigma, 1^sigma}
  ={1-sigma} -> sigma. all-sigma. []
- (D) only (dup max, no 1s): t <= 3-2k <= -5 -> S={1-sigma, 1-sigma}
  -> sigma. all-sigma. []
- (R) only (all-ones (1^k), k>=5): R-child (1^(k-1)) k_c>=4: all-sigma_c
  -> 1-sigma. S={1-sigma, 1^sigma} -> sigma. all-sigma. []
- (U) only: impossible for k>=4 (non-max piles would be 1s -> R present).

Realizability invariants machine-checked over ALL comps s<=40 (X11):
k=2 -> t>=-1; dup-max k>=3 -> t<=3-2k; all-ones -> t=3-2k;
C-class (t<0, tau2<0) -> k>=3; k=3 one-1 non-dup -> t>=-3;
U-child=(1,1,1) only for (2,1,1); R-child=(1,1,1) only for (1,1,1,1). []

## 4. Corollaries (all universal, proved)

1. K3764 R2 universal: inside C = {t<0, tau2<0} (which forces k>=3,
   since k=1 gives t=n>=1 and k=2 gives tau2=b-a+2>0 when t<0), the
   master law reduces to Row_3 = P(t+2): P(1)/P(0) for t in {-1,-2},
   all-sigma for t<=-3. This proves K3764's R2 census universally and
   closes the Row_3 half of U2.
2. d>=3 <=> t<=-3 inside C: d>=2 is exactly C (K3762: Row_1 all-sigma
   iff t<0; K3763: Row_2 all-sigma iff tau2<0); within C, Row_3
   all-sigma iff t+2<0 iff t<=-3.
3. The k>=3 branch threshold t+2 = 2n-s-k+3 is the Row_3 analogue of
   tau2 = s-k-2n+4 for Row_2 (K3763): note t+2 = 5-tau2-2k... the two
   parameterizations are linked by tau2 + (t+2) = 7-2k.

## 5. Machine layers (this kit, output/verify_row3_xcheck.txt)

X0 pin (5 published files byte-exact vs the 0915z MANIFEST: engine.py,
rowengine.py, both outputs, MANIFEST; NOTES.md absent on main = genuine gap;
on-main verify_row3.py cannot run and != the pinned original, see X0/X9) /
X1 engine cross-implementation 1,392 cells / X2 rowengine
vs raw engine 4,074 cells / X3 law vs rowengine ALL comps s<=17 y<=60
(1,211 comps, 73,871 cells) / X4 law vs raw engine ALL comps s<=13 y<=40
(15,252 cells; exceeds the 0915z s<=12) / X5 families / X6 random s<=30 /
X7 C-class corollary s<=19 y<=80 / X8 TAMPER 5/5 / X9 provenance /
X10 Row_4 census extension: C & t<=-3, s<=24 y<=120, all AS /
X11 realization invariants s<=40.

## 6. Epistemic boilerplate

pinned engine model 447f639d semantics only. 11x11 empty board out of
jurisdiction (UNKNOWN unchanged). No verdicts consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py not run (PC unreachable, scheduled
session). The Row_4 statement (K3767) remains a census-backed conjecture;
its universal proof is the open next step (U2 R3 half / U1 d=3 case).
