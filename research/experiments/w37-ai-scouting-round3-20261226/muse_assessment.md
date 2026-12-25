# Scout assessment: Muse round 3 (task-13)

Date: 2026-12-26 (Asia/Tokyo). Scope: brainstorm only; no tracked edits/commits, no heavy compute.

## Run log and raw paths

- Prompt: `scratch/opencode-round3-muse/prompt-brainstorm.md` (9173 chars, updated frontier + LS construction).
- Attempt 1 (`brainstorm1`): `opencode run --standalone --auto -m opencode/muse-ember-1.1-free#max --format default`.
  Timed out at 300.45 s (exit code null), stdout 0 bytes because the model emitted only an
  `interview_submit_state` tool call at 04:42:02 and the process was killed. stderr:
  `> orchestrator - muse-ember-1.1-free`. Meta: `brainstorm1.meta.json`; raw:
  `brainstorm1.raw.txt` (empty), `brainstorm1.stderr.txt`.
- Attempt 2 (`continue1`): same session `ses_d514b06abffeTYJ24Xkkq2S0fz`, `--format json`, 180 s budget,
  resume message `prompt-resume.md` forbidding tools. Finished in 150.43 s, exit code 0, 3,876 output tokens.
  - Raw NDJSON event stream (includes a few final text events and step_finish): `continue1.raw.txt` (12,931 bytes)
  - Extracted final answer (11,630 chars): `continue1.answer.md`
  - Meta: `continue1.meta.json`; stderr empty: `continue1.stderr.txt`
- Total model wall time = 300.45 + 150.43 = 450.88 s. This is one brainstorm (timed-out attempt completed by resume), not two independent generations. No second critique run was made; the critique below is the scout's.
- Note: `--format default` did not print the aborted turn, while `--format json` streamed the final answer cleanly. For future Muse runs prefer `--format json`.

## Verified literature facts (external evidence, checked 2026-12-26)

Sources fetched:
- https://export.arxiv.org/api/query?search_query=ti:%22m-ovoids%20of%20parabolic%20quadrics%22 (arXiv:1509.00550 abstract)
- https://ar5iv.labs.arxiv.org/html/1509.00550 (Feng-Momihara-Xiang, "A family of m-ovoids of parabolic quadrics")
- https://export.arxiv.org/api/query?search_query=all:%22m-ovoids%22%20AND%20all:%22Q(4,q)%22 (arXiv:1905.06085 abstract; arXiv:1509.00550)
- https://ar5iv.labs.arxiv.org/html/1905.06085 (Feng-Tao, "An infinite family of m-ovoids of Q(4,q)", intro/table/group)

Facts:
1. FMX 1509.00550: construct (q-1)/2-ovoids of Q(4,q) for q = 3 mod 4; q=7 gives m=3 (150 points, i.e. line-side 3-cover of W(3,7)). Also (q+1)/2-ovoids for q = 1 mod 4. Group for q=7: A=<H,sigma,tau> of order 2(q^2-1)=96, H cyclic of order (q^2-1)/2=24; model f=x1*x2+y^(q+1)-z^2.
   Published A-orbit sizes on Q(4,7) points: 2 (x1), 6 (x1), 8 (x1), 24 (x4), 48 (x6); total 2+6+8+96+288=400.
   Consequence: an A-invariant m=2 ovoid would need 100 points from these orbits; no subset sum works (100 mod 24 = 4 is unattainable from small lengths {2,6,8}). So A-invariant 2-ovoids are impossible by a 13-orbit count.
   An A-invariant m=4 ovoid (200 points) requires either the unique length-8 orbit alone or the length-2+length-6 orbits, plus 192 points from 24/48 orbits. This is feasible on sizes alone; orbit incidence ILP with 13 binary variables decides it at negligible cost.
2. Feng-Tao 1905.06085: (q-1)/2-ovoids of Q(4,q) for q = 1 mod 4, q>5, with G=<H,tau> of order q^2-1. Together with FMX, m=(q-1)/2 exists for all odd q.
3. Feng-Tao's intro, quoting Bamberg-Kelly-Law-Penttila (JCTA 2007) Table 1 for Q(4,q): q=7 known m = 1,3,4,5,7; unknown m = 2,6.
   Therefore m=4 point hemisystems of Q(4,7) (= line-side 4-covers of W(3,7)) are already known in the literature, not a new existence question. Feng-Tao state: a hemisystem of H(3,q^2) for odd q, by duality gives a (q+1)/2-ovoid of Q^-(5,q), whose intersection with a non-tangent hyperplane yields a (q+1)/2-ovoid of Q(4,q). At q=7 this is m=4. Any new m=4 candidate must be compared by canonical form against the literature m=4 family, not just the 12 Singer covers. (Whether the literature family is exactly the Singer/GSp orbit already known is not settled here.)
4. m=2 is genuinely open in the literature as of 2019; Y0 (found computationally) would be a notable 2-ovoid of Q(4,7).
5. Caveat: the first Muse prompt incorrectly said literature m=4 point hemisystems were unknown; Muse thus marked all literature memory unverified and did not use FMX. Read its FMX remarks as speculation only.

## Scout-added constructive route from the verified literature (not in Muse output)

Known Q(4,7) point m-ovoids: m=1 (ovoids, 50 pts; classical elliptic-quadric hyperplane sections exist), m=3 (FMX, 150 pts), m=4 (known, 200 pts), m=5 (complements of 3), m=7 (complements of 1).
Because covers are additive on disjoint point sets and subtractive on contained ones:
- FMX 3-ovoid M3 and classical ovoid O: if M3 cap O = empty then M3 union O is a 4-ovoid (non-Singer likely); if O subset M3 then M3\\O is a 2-ovoid of size 100.
- Two FMX 3-ovoids M1,M2: inspect k_L = |M1 cap M2 cap L| on every Q-line L. If k_L = 0 all L: M1 union M2 is a 6-ovoid, whose complement is a 2-ovoid. If k_L = 1 all L: M1 cap M2 is an ovoid, M1\\M2 and M2\\M1 are 2-ovoids and M1 symmetric-difference M2 is a 4-ovoid. If k_L = 2 all L: M1 cap M2 and symmetric difference are both 2-ovoids. (k_L=3 means equal.)
- More generally any two known covers of the same or different m can be combined only when the per-line overlap is constant; the pilot must test constant profile, not just total intersection size.
Pilot cost: build FMX A (order 96) and its orbits (paper gives explicit model/orbits), get one/few 3-ovoids from the orbit-selection construction; construct classical ovoids as non-tangent hyperplane sections (or GSp orbit of one); bitset intersections over 400 lines and 400 points: minutes. Also run the 13-orbit A-invariant m=4 ILP above.
Honest weaknesses: FMX explicitly constructs m=3, not m=4, at q=7; containment/disjointness is a strong coincidence and may fail; A-invariant checks are orbit-ILP flavored and must be skipped if the A order-96 group was already among the earlier orbital-profile runs. If FMX m=4 orbit subsets exist, that is likely the fastest path to a non-Singer 4-cover. I did not implement or run this (scope: scout, no heavy compute).

## Ranked assessment of Muse final answer

Muse final answer: `continue1.answer.md`. Its derivable claims D1-D5 and pilots 1-7:

D1 (verified, key): Y0-disjoint 2-cover Z exists iff an m4 cover S containing Y0 exists (S=Y0 union Z; Z=S\\Y0). Correct because degrees add 2+2=4 and subtract 4-2=2.
D2 (verified subject to K3293): any such S invariant under nontrivial H<=Stab(Y0) would make Z H-invariant, contradicting K3293 trivial stabilizer (unless H acts trivially on lines, not the case). Extension may still be invariant under h not in Stab(Y0). Correct and gives Pilot 1 its gap.
D3 (correct): a degree<=3 hypersurface cannot meet each Q(4,7)-line in 4 points unless it contains Q; degree 4 is first possible. Limited practical use.
D4 (correct): LS/Omega3(7) pair A,B merged on Q-points and split on Q-lines; reversed AB for Q-point 4-ovoid would require merge on Q-lines and split on Q-points. Same pair cannot be dualized; naive polarity sends LS point-side W hemisystem to wrong object type.
D5 (plausible but not independently verified): no hyperbolic-quadric Q+(3,7) regulus trade of volume 8. Muse's algebra is a sketch; treat as heuristic against the simplest grid trade, not as a theorem unless checked.

Pilot 1 - prime-order-symmetric m4 extension S containing Y0 (h-invariant, h not in Stab(Y0)):
  New gap via D1-D2; K3293/K3294 only kill invariant 2-covers, and K3291 only shows known Singer/GSp m4 containers do not contain Y0. Cheap: reuse 14 prime-order class reps, orbit variables, force orbits meeting Y0 to 1, CP-SAT Ax=4. Decisive SAT gives disjoint 2-cover Z=S\\Y0; all UNSAT gives no prime-symmetric extension. Weakness: still a symmetry/orbit ansatz, success 5-15% by Muse; closure union Y0 cup hY0 quickly exceeds 200 for many classes, involutions best. Verdict: PILOT-WORTHY (scout rank 2; cheap, clear).

Pilot 2 - volume-8 trade hunt then switching into Singer/known m4:
  Directly attacks untested a=8 of K3296. Binary CP-SAT with fixed l0 and orbit representatives under its stabilizer; if trade found, switch inside known covers and canonical-test novelty. Weakness: D5 says no regulus source; trade may not exist or may be much larger; UNSAT in all fixed cases proves no a=8 trade (valuable lower bound). P(trade) about 20% per Muse; conditional novelty about 30%. Verdict: PILOT-WORTHY (scout rank 3).

Pilot 3 - cyclotomic F49 two-character scan:
  Model Q(4,7) as N(u)+vw+z^2, scan A subset mu8 (u^6) x B subset F7 union infinity (N(u)/z^2), 65,536 sets, then exact line test. Weakness: ansatz is Muse's invention, not FMX's group (verified FMX group has order 96 and richer orbit stratification), q=7 is 3 mod 4 and not covered by FMX's (q-1)/2 family; arbitrary two characters unlikely. Verdict: SPECULATIVE / low priority. Cheap negative only kills the ansatz.

Pilot 4 - lexleader CP-SAT under Stab(Y0):
  Only rigorous potential nonexistence proof route, but improvement over K3296 is modest (lex symmetry breaking under order-16 stabilizer + 300 non-Y0 line variables). Unknown/inconclusive likely. Verdict: OPTIONAL (not top-3; maybe 15% decisive, hours). Not a constructive route.

Pilot 5 - tangent section of d=3 LS/Omega3(7) hemisystem to Q(4,7):
  Most genuinely novel literature-guided construction in Muse output. d=3 Q(6,7) LN hemisystems are 2^n choices of side per A-orbit on planes (A order 336); restrict to planes through p in Q(6,7), identified with lines of tangent Q(4,7), impose exactly 4 selected planes through each tangent point/line. q=3 pilot cheap (364 points? verify counts; A order24); q=7 needs ~2918 A-orbit bits by Muse estimate and 400 tangent constraints, perhaps large but structured. Weakness: section counts may be forced unbalanced; q=3 success does not imply q=7; CP-SAT size at q=7 uncertain; P about 3-5% per Muse. Verdict: PILOT-WORTHY for novelty (scout rank 1), test q=3 first.

Pilot 6 - reversed AB with new pair (anisotropic point/O^-4(7)-type or 2+2+1 or hyperbolic-point Levi stabilizers):
  Correct criterion merge on Q-lines/split on Q-points, but likely already inside orbital-profile dead end; any success yields B'-invariant m4 likely already tested. Muse itself rates 2-3%, half day. Verdict: KILL/deprioritize unless exact untested pair is confirmed.

Pilot 7 - Q9.1 as trade support rather than symmetry:
  Not actionable without Q9.1 line-set definition; invariant route already dead. Verdict: KILL as new route; support-only speculation.

Muse explicit kills (mostly endorsed): LN same-pair reversed AB; regulus trade (D5 sketch); degree<=3 sections; union of disjoint classical ovoids (two elliptic hyperplane sections overlap; Muse's "all ovoids elliptic" is unverified memory, but union-of-classical-ovoids needs disjointness which generically fails); unfixed global search/more compute; bent/SRG slogan without coordinates; Singer covers containing Y0 (already K3291: intersections 46-54, no contain/disjoint; GSp transports 37-63).

## Scout top-3 recommendation

1. LN d=3 tangent-section parameter scan at q=3 first, then q=7 (Muse Pilot 5), because it is the only route that could produce a genuinely new non-Singer 4-ovoid family from the new literature. It does not duplicate the teammate's d=2 invariance test.
2. Prime-order-symmetric m4 extension of fixed Y0 (Muse Pilot 1), exploiting D1/D2. Very cheap; SAT would immediately give a disjoint 2-cover and hence asymmetric 2-cover target.
3. Volume-8 trade with full symmetry fixing (Muse Pilot 2), first untested trade volume; either finds switching source or raises lower bound.
Parallel must-check (conditional): FMX order-96 group A orbit ILP for A-invariant m4 (13 orbits, sizes allow only two patterns) and intersection profiles of FMX 3-ovoids with classical ovoids/other FMX 3-ovoids, if not already covered by earlier orbital-profile work. If A was already tested, ignore.

Raw deliverable directory: scratch/opencode-round3-muse/ (new, untracked scratch only).
