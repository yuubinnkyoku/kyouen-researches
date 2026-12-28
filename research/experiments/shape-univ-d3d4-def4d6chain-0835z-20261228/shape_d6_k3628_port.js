'use strict';
// shape_d6_k3628_port.js — s6() ported VERBATIM from the 0745z lane's kit
// research/experiments/shape-univ-d5d6d7-k1-15-0745z-20261228/shape_d6.js (K3628),
// with the CLI driver replaced by an equivalence driver. Port preserves every
// branch, constant and comment of s6() byte-for-byte; only the driver differs.
// Cross-lane equivalence check (K3627 precedent):
//   (a) def5d6claim (this lane, 0835z)  vs s6(s,X,par)  [kappa=5, odd -> par]
//   (b) def4d6claim (K3621 canon)      vs s6(s,X,parp) [kappa=4, even -> parp]
// In-domain envelopes: (a) s=11..30, (b) s=10..30.
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
function s6(s, X, P) {
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) return P(s);                    // ones
  if (Y.length === 1) {                               // m1
    const m = Y[0];
    if (m === 2) return 0;
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);                                      // r >= 3
  }
  if (Y.every(y => y === 2)) {                        // p2
    if (r === 2) return 0;                            // kappa-independent
    return P(s);
  }
  if (Y.every(y => y === 3)) {                        // p3
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  const mu = Y[Y.length - 1];
  const R = Y.filter(y => y !== 2);
  const j = Y.length - R.length;
  if (mu >= 4) {                                      // mu4/mu5 unified
    if (r === 0) return 0;
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  if (mu === 3) {                                     // mu3 unified
    if (r === 1) return 1;
    if (r === 2) return 0;
    return P(s);
  }
  // mu2: min(Y) === 2, mixed with parts >= 3
  if (r === 1) return P(s);
  if (r === 2) return 0;
  if (r >= 3) return P(s);
  // r === 0
  if (j === 1) return 1;
  if (R.length === 1 && R[0] === 3) return 1;          // R=[3] exception
  return P(s);
}
module.exports = { s6, par, parp };
