'use strict';
// K0832 single-token closed form v(x,z,R) (published theorem, transcribed)
function q(k){ return k % 2 === 1 ? k : k - 1; }
function v(x, z, R) {
  if (z === 0) return Math.min(R, x) % 2;
  const L = x + z + 1;
  if (z === x) {
    if (R % 2 === 1 && R <= 2*x - 1) return 2;
    if (R % 2 === 0 && R <= x - 1) return 0;
    return x % 2;
  }
  if (1 <= z && z <= x - 1) {
    const m = q(z);
    if (R % 2 === 1 && R <= m) return 2;
    if (R % 2 === 0 && R <= m) return 0;
    if (R < L - 1) return (R + z) % 2;
    return x % 2;
  }
  const m = q(x);
  if (R % 2 === 1 && R <= m) return 2;
  if (R % 2 === 0 && R <= m) return 0;
  return x % 2;
}
module.exports = { v, q };
