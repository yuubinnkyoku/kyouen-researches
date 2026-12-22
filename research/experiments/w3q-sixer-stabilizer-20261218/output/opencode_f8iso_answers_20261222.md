# opencode F8-isomorphism-classes brief: model answer (2026-12-22)

Brief: `opencode_brief_f8iso_20261222.md`. Model: deepseek-v4.1-flash-free via opencode CLI (muse was not run this round).
Model statements about literature were not verified here.

## deepseek-v4.1-flash-free (final answer)

## 1. Completeness / exactness: sound conclusion, misplaced argument

**The structured-search completeness is not doing any work.** The proof of “exactly 30” is:

- The F8 tangent profile is a genuine F8-isomorphism invariant (F8-projective maps preserve X(F8), tangent planes, F8-lines, F8-points).
- 30 distinct profile values among the 36 reps ⇒ ≥ 30 F8-classes.
- Six explicitly verified isomorphisms merge the 5 collision groups (3+2+2+2+2 = 11 orbits → 5 classes; 25 singletons) ⇒ ≤ 30 F8-classes.
- Hence =30, and the profile is injective on these 30 classes. Any “hidden” merge would violate the 30-value lower bound, so no search-completeness claim is needed.

So even if a mode’s WLOG basis restriction were shaky or the 3-point filter/pruning were unsound, the count is unaffected as long as the six homogeneous checks are right. Conversely, the conclusion stands or falls on (i) profile-invariance and its computation, and (ii) the six checks — not on search completeness. Presenting the search as the “completeness argument” puts the burden in the wrong place and invites attacks on the wrong lemma. (The WLOG restrictions are in fact plausibly complete for existence — the loci are intrinsic and an iso maps them to themselves — but you never need to prove that.)

**Real red flags:**

- **Scope.** “Exactly 30 F8-isomorphism classes” is only true for the *image of the 36 F2-classes*. It is not the total F8 census; the full count over F8 is far larger (order q⁵). Headline/title must say “among the F2 base changes”. K2955’s 限界 says this; the title/brief does not.
- **“F8 tangent profile is complete”** is a cardinality coincidence on a 30-element set, not a structural theorem. It says nothing about F8-classes not arising from F2, and does not survive base change. Qualify it every time as “complete on this 30-class subset”.
- **Homogeneous check is airtight only if λ is one global scalar** (not pointwise proportionality). The JSON shows a single `lambda` and `homogeneous_bad: 0`, so fine; note that degree-3 forms are determined by evaluation on all 585 points since 3 < q+1, so this is a real isomorphy proof provided M is invertible.
- **Doc arithmetic slip:** K2954 says “30 値 (5 衝突群 + 26 単独)” — 5+26=31. The 5 groups hold 11 orbits; singletons are 25. Correct K2954.
- **Naming:** `class_f8` in the JSON is the *Frobenius* class (coarser; C20, C3, etc. recur across distinct F8-classes). Rename to `frobenius_class` so it is not confused with the 30 F8-classes, especially when discussing “power[4]: 36→7”.

## 2. Literature: partly consistent, but the “20 types for F8” claim is a misreading

I pulled Karaoğlu’s paper (*Non-singular cubic surfaces over F₂ᵏ*, Turkish J. Math. 2021) and Betten’s data table. What they actually say:

- The object is **Dickson (diagonal) cubic surfaces**, not all smooth cubics.
- “Types” are the tuple (e,f,g,h) = (#Eckardt, #double, #single, #not-on-line), explicitly **not** an isomorphism invariant: “Two surface with the same type can be distinct.” So “types ≠ classes” is right, but comparing your 30 (all F2-forms) with any type count is apples-to-oranges.
- The number **20 is not a count of F8 types**: §5.4 says “20 of the Dickson surfaces have the property that all 27 lines appear in extension field of degree at most 6.” That is a statement about Dickson surfaces over F2. The F8 classification is Thm 4.4. Cite it correctly.
- **Genuine matches (strong):**
  - Thm 4.4: the two 27-line surfaces with 13 Eckardt over F8 are isomorphic, unique 27-line surface, Aut order **192** (Tekirdağ 1). Matches your 66912/67195 merge and mass_C1(8)=1/192; Betten’s q=8 data row also gives ProjStabOrder 192, nbLines 27, nbE 13.
  - Type/point matches: your 15-line 15-Eckardt class (105 pts) = (15,0,90,0), Aut 2160; 68173 = (1,42,48,14), Aut 6; 66891/69969 (57 pts, 1 line, 0 Eckardt) = (0,0,9,48), Aut 144. All `aut_f2` values in each merged class divide the published Aut_F8 (720,18,18 | 2160; 12,24 | 192; 48,6 | 144).
  - Counts by number of lines agree: 27:1, 15:2, 7:2, 5:2, 0:4; 3-line 9 vs 8, 1-line 8 classes (from 9 orbits) vs 9 Dickson surfaces in 5 types.
- **Caveat:** correspondence is only partial because your census includes non-Dickson classes; document it as a partial cross-check, not a full validation.

Verdict: consistent where comparable, and the split-surface/192 match is a real independent confirmation; but correct “20 types for F8” to §5.4.

## 3. Best next computation

**Do Aut_F8 first, then the F16 tangent profile.**

**Aut_F8 (cheap, closes the stated gap):**
- Run the self-isomorphism frame search (T = S) and count all M with S(Mp) = λS(p), or extract the F8-fixed part of Aut via the 27-line/Frobenius action. Compute once per F8-class (conjugacy makes |Aut_F8| constant across a merged class).
- Free divisibility checks already exist: 720,18,18 | 2160; 12,24 | 192; 48,6 | 144; 66913/67194 (12,24) must be 48 or 576; 66881/67145 (48,6) constrained similarly. Any failure falsifies a merge or the literature match.
- This turns the literature comparison into numerical coincidence and validates the 6 isomorphisms independently.

**F16 tangent profile (feasible; genuinely new):**
- Cost: 36 × 4369 pts × (17 in-plane line checks·4 evals + 273 in-plane point evals) ≈ 5×10⁷ cubic evals; fine in C++ (the repo already has C++ iso scan) or slow-but-ok vectorised Python. The real wall is only *resolving* collisions (4369 pts / 70161 lines), echoing Karaoğlu’s inability to compute Aut over F16+.
- Sharp prior: because F16 contains both F4 and F8, both F4- and F8-isomorphisms are F16-isomorphisms. So N_F16 ≤ #join(F4-partition, F8-partition) ≤ min(25,30)=25 (compute the exact join from the saved partitions first — ≈19 if nontrivial supports are disjoint), and N_F16 ≥ 7 Frobenius classes. Testing 7 ≤ N_F16 ≤ 25 (and whether F16 = join, i.e. no cohomological “new” merges) is a concrete, bounded question.
- The F16 tangent profile gives a lower bound; if it yields fewer values than N_F16, collisions need structured F16 searches — that is the expensive step, so only attempt if the profile count is already near the bound.

**Skip twist/descent for now** — the 36→30 partition is already the descent datum; explaining multiplicities via H¹(F8/F2, Aut) is commentary, not the next computation.

Concrete order: (a) join-count + Aut_F8 divisibility check (minutes), (b) Aut_F8 orders for the 30 reps, (c) F16 tangent profile on the 36 reps, (d) only then F16 collision resolution if needed.