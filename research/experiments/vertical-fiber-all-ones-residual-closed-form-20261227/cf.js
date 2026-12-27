'use strict';
// Closed-form candidate CF(k,z,R) for the all-ones residual family H(R;(1^k);z), kappa=1.
// q(n) = largest odd <= n
function q(n){ return n % 2 === 1 ? n : n - 1; }
function CF(k, z, R) {
  if (k <= 0) return 0;
  if (R <= 0) return 0;
  if (z <= 0) {
    // z=0 row: mex{ CF(k-1,1,R-1) } = 1 iff that child is 0 (mex{0}=1, mex{1}=0, mex{2}=0)
    return CF(k - 1, 1, R - 1) === 0 ? 1 : 0;
  }
  if (z >= k + 1) {
    // merge regime B_k
    const m = q(k);
    if (R % 2 === 1 && R <= m) return 2;
    if (R % 2 === 0 && R <= m) return 0;
    return k % 2;
  }
  // 1 <= z <= k
  if (z % 2 === 1) {
    const j = (z - 1) / 2;
    if (k % 2 === 1) {
      // k odd, z=2j+1
      if (R % 2 === 1 && R <= k) return 2;                       // 2s
      if (R % 2 === 0) {
        if (R <= 2 * j) return 0;                                // low even band
        const t = R - (2 * j + 4);
        if (t >= 0 && t % 4 === 0 && R <= 2 * k - 2 * j - 2) return 0; // step-4 zero band
        return 1;                                                // remaining evens (incl. tail)
      }
      // R odd, R > k
      if (R >= 2 * k - 2 * j - 1) return 1;                      // tail
      if (R >= k + 2) return 1;                                   // mid odd band
      return 1;                                                  // (no other odd > k below k+2 for k odd)
    } else {
      // k even, z=2j+1 (z<=k-1 since z odd, k even... z<=k means z<=k-1)
      if (R % 2 === 1 && R <= k - 1) return 2;                    // 2s
      if (R % 2 === 0) {
        if (R <= 2 * j) return 0;
        const t = R - (2 * j + 4);
        if (t >= 0 && t % 4 === 0 && R <= 2 * k - 2 * j - 4) return 0;
        if (R <= 2 * k - 2 * j - 2) return 1;
        return 0;                                                // tail 0
      }
      // R odd, R > k-1
      if (R >= 2 * k - 2 * j - 1) return 0;                       // tail
      if (R >= k + 1) return 0;                                   // mid odd zeros
      return 1;                                                  // R = k (odd, since k even? no k even => R=k even) -- unreachable guard
    }
  } else {
    const j = z / 2; // j >= 1
    const far = 2 * k - 2 * j + 1;
    if (R % 2 === 1) {
      if (R <= 2 * j - 1) return 2;                               // near 2s
      if (R === far) return 2;                                    // far 2
      if (R <= 2 * k - 2 * j - 1) {
        // alternating band [2j+1, 2k-2j-1]: 1 if R = 2j+1 mod 4
        return ((R - (2 * j + 1)) % 4 === 0) ? 1 : 0;
      }
      return k % 2;                                               // tail beyond far
    }
    // R even
    if (k % 2 === 1) {
      return R <= k - 1 ? 0 : 1;
    } else {
      return R <= 2 * k - 2 * j ? 0 : 0;                          // all evens 0 (tail 0)
    }
  }
}
module.exports = { CF, q };
