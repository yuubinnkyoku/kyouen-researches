Let $S$ be the 192 trade points, $U$ the other 208 points, and $\mathcal F$ the 352 lines outside $A\cup R$. An anchored free part satisfies $|F|=76$, degree $1$ on $S$, degree $2$ on $U$; both orientations use this same system.

**1. One fixed $D_R$, unrestricted disjoint partner.**  
Fix an instant $D_R=R\cup F$. For $E$ use variables $e_L$ on the 300 lines outside $D_R$, with $\sum_{L\ni p}e_L=2$ for every point $p$. Do not require $E$ to contain $A$; that is the already-infeasible coupled anchored restriction. If disjointness is infeasible, minimise $|E\cap D_R|$ over all 400 lines.  
*Cost:* feasibility likely seconds–minutes, by analogy with the 0.15–0.3s anchored/trade solves; optimisation proof budget up to 1h.  
*Positive:* overlap $0$ certifies the first disjoint pair of 2-covers and a decomposable m4 $D_R\cup E$. A proved positive minimum certifies no disjoint partner for the whole orbit of $D_R$.  
*Chance of a disjoint partner within hours:* **10%**.

**2. Random-objective anchored extremes, screened by invariants.**  
Keep the anchored variables $x_L$, $L\in\mathcal F$. For about 200 seeds choose random weights $w_L\in\{-3,\ldots,3\}$, maximise $\sum w_Lx_L$, and block each exact optimum found. For every optimum compute invariants of its 8-regular line-intersection graph: triangle and 4-cycle counts, spectrum, and automorphism-group order; compare with baselines from $H_A,H_B,Y_0$.  
*Cost:* allowing 1–10s per optimisation gives under roughly 1h total.  
*Positive:* a signature outside the three known baselines certifies a new graph profile. Trivial automorphism certifies an asymmetric cover not obtainable from the known involution-fixed covers.  
*Chance of a genuinely new profile/asymmetric example:* **15%**.

**3. Anchored m4 by LP gate plus seeded completion.**  
Solve first the LP relaxation for $G\subseteq\mathcal F$: $|G|=176$, degree $3$ on $S$, degree $4$ on $U$, $0\le g_L\le1$. If infeasible, a Farkas certificate proves no anchored m4 for $t_1$. If feasible, sample anchored $F$’s from idea 2, force $F\subseteq G$, and solve the residual problem: choose 100 lines from $\mathcal F\setminus F$ with degree $2$ everywhere. Repeat with short per-seed caps.  
*Cost:* LP seconds; up to 100 seeded completions within a few hours.  
*Positive:* an anchored m4 containing $R$ and avoiding $A$ (its complement gives the other orientation).  
*Chance:* **5–10%**, lower if the LP is infeasible.

**4. Extract the $t_2$ obstruction; minimise distance between anchored parts.**  
For $t_1,t_2$, compute the free-system LP relaxation and, if needed, a deletion-filtered CP-SAT infeasible subsystem. Also compute the $A$–$R$ bipartite graph (24+24 vertices, 8-regular, 192 edges), its components/cycles/spectrum/automorphism, and the distribution of $|L\cap S|$ over $L\in\mathcal F$. Use the $t_2$ support as a screen against analogous concentrated point sets in future trades. Separately, for two anchored free parts $x,y$ with $x\ne y$, minimise $\sum_L|x_L-y_L|$.  
*Cost:* LP/IIS diagnostics minutes; coupled optimisation (704 binaries) minutes–1h, encouraged by the 0.26s coupled infeasibility proof.  
*Positive:* a sparse $t_2$ certificate explains why $t_1$ succeeds and steers trade selection. Minimum distance $2s$ gives trade sides $F\setminus F'$, $F'\setminus F$; if $s<24$, the trade is indecomposable, and its invariants lie outside known small-trade signatures, it is genuinely new.  
*Chance:* **80%** for a useful $t_1/t_2$ distinction; **10%** for a genuinely new smaller trade.
