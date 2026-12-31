# Fast lane declaration: K8302 — caps m=4 row L(6)=(6,1): below-set is the single interval [4, e(v)] for ALL v >= 2 (Theorem EXITL6-SI, universal upgrade of K8300's finite observation)

- Timestamp: 2026-12-31 12:40Z (1100z fast-lane session, continuation after K8300; parallel-run note: the 12:33:15Z K8301 declaration (b33dff97, L(7) exit) belongs to another lane — this item is the K8300 remaining task (4) "below-set single-interval universalization", no overlap).
- Lane: fast lane. Prior state at declaration: HEAD b33dff97 (K8301 L(7) declaration, other lane). K8302 confirmed free (commit log; K8301 is the latest declared number).

## Claim to be proven (universal theorem, caps model, m=4, row L(6)=(6,1), d=2 side)

Conventions: t >= 4, w >= 4, v := w-2 >= 2, N = t(w-1), below ⟺ B < Phi(5) ⟺ V >= 1 (proposition delta_5, K8287), e(v) := max{t >= 4: V(t,v) >= 1}.

**Theorem EXITL6-SI (universal)**: for L(6)=(6,1) and all v >= 2,

    below-Phi(5)  ⟺  4 <= t <= e(v),

i.e. the below-set is the single interval [4, e(v)] for EVERY v >= 2 (K8300 verified this only for v <= 60, t <= 1200, grade: finite). Together with K8300's endpoints (NumL6(3v-13,v) >= 0 for v >= 6, NumL6(3v+1,v) < 0), the corridor 3v-13 <= e(v) <= 3v (v >= 6) now has universal interior coverage: L(6)'s below-map is fully closed (below ⟺ single interval, e in the corridor).

## Proof architecture (leaner than K8300's corridor proof)

Raw form + rational Pascal form as in K8300 (P_L6): V*D* = C(N-6,t-1)*NumL6 + 17*D*, D* = t(tv)(tv-1)(tv-2)(tv-3)(tv-4), NumL6 degree 7 in t.

(a) **Lemma U6-SI (ascending cascade, NEW, v >= 19)**: A_k(v) := D^k NumL6(4,v) > 0 for k = 0..6 and all v >= 19 (seven v-polynomials, degree 5, per-term scale bounds nb <= 303; numerically positive from much smaller v: k=6 from v=19 is the binding layer) + D^7 NumL6 = -5040(v^4+8v^3+10v^2+5v+1) < 0 constant ⟹ NumL6 is single-peaked on [4, inf) with NumL6(4,v) > 0 ⟹ NumL6 >= 0 exactly on the single interval [4, t*(v)]. The ascending cascade REPLACES K8300's 8-layer negative cascade for v >= 19: unimodality gives Num < 0 beyond t* directly.
(b) **Endpoints (K8300 reuse)**: P(v) = NumL6(3v-13,v) >= 0 for v >= 6 (degree 9, positive lead, nb = 24991) ⟹ t* >= 3v-13; E0(v) = NumL6(3v+1,v) < 0 (v-poly, negative lead, nb = 19) ⟹ t* <= 3v for v >= 19.
(c) **Lemma R6-SI (sign-transfer chain, NEW crude form, v >= 19, t >= 3v-12)**: C(N-6,t-1) >= (n/(t-1))^(t-1) >= (v+1)^(t-1) and g(t) := (v+1)^(t-1)/(17 t^6 v^5) increasing for t >= 45 (step (v+1) t^6 > (t+1)^6: 20*45^6 > 46^6), base g(3v-12) >= (v+1)^44/(17(3v)^6 v^5) >= 3^11 v^11 / (12393 v^11) > 1 (uses (v+1)^4 >= 3v for v >= 19) ⟹ C > 17 D* on [3v-12, inf) ⊇ [t*+1, inf) ⟹ Num <= -1 ⟹ V < 1 beyond t*.
(d) **Small-v branch (v in [2,18])**: direct exact V-scan on [4,60] (below-set = [4, e(v)], e(v) <= 54, contiguity as exact finite fact) + negative cascade D^k NumL6(60,v) < 0 for k = 0..7 (fixed base, 8x17 exact checks) + chain for t >= 60 (rational base (10v+9)/10: 29*60^6 >= 10*61^6 step, 29^59 > 17*60^6*18^5*10^59 base) ⟹ V < 1 on [60, inf).
(e) Assembly: v >= 19 below ⟺ [4, t*] with 3v-13 <= t* <= 3v; v in [2,18] below ⟺ [4, e(v)] by scan. Universal single interval.

## Verification plan

Verifier verify_exitL6_single_interval.py (stdlib only, fail-closed): G1 engine regression + raw 3-level form; G2 Pascal identity grid + NumL6 closed forms + D^7 constant; G3 ascending cascade (A_k identities + positive_forall_ge from 19 + step identity + unimodality corroboration); G4 endpoints (P(v) nb=24991 + E0 + grids); G5 chain (crude pieces + exact bases + corroboration grids); G6 small-v (scan + cascade at 60 + chain); G7 assembly (Num-level exit bisection v=19..300 inside corridor, V-level exit v=2..60, engine end-to-end, B-level, tightness e(2)=6, e(200)=587).
