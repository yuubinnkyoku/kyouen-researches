// パターン {0,0,1}（2,1,0）の和空間直接探索
// E0(y,z) = z^2 - S0*z + 2*S0*y - 2*y^2 - u + 2 = 0  (u = x0*x1, double row0)
// (i): dz*(S2-S0) = -2*dy*(S0-S1)
// D_x = S0^2 - 4u = dx^2 (x行の差分平方)
// E1(x_c,z_d) = x_c^2 + z_d^2 - S1*x_c - S1*z_d + 2*v + 2 = 0  (v = y0*y1)
function main() {
  const B = 60; let found = 0;
  for (let S0 = -B; S0 <= B; S0++)
  for (let S1 = -B; S1 <= B; S1++)
  for (let S2 = -B; S2 <= B; S2++) {
    if (S0 === S1 || S1 === S2 || S0 === S2) continue;
    const A = S2 - S0, Bv = -2 * (S0 - S1);
    if (A === 0) continue;
    for (let dy = -2*B; dy <= 2*B; dy++) {
      if (dy === 0 || Math.abs(dy) % 2 !== Math.abs(S1) % 2) continue;
      // dz = Bv*dy / A
      if ((Bv * dy) % A !== 0) continue;
      const dz = (Bv * dy) / A;
      if (dz === 0 || Math.abs(dz) > 2*B || Math.abs(dz) % 2 !== Math.abs(S2) % 2) continue;
      const y0 = (S1 + dy) / 2, y1 = (S1 - dy) / 2;
      const z0 = (S2 + dz) / 2, z1 = (S2 - dz) / 2;
      // matching 1: (y0,z0),(y1,z1); matching 2: (y0,z1),(y1,z0) — dz の符号で吸収されるので matching 1 で十分
      for (const [ya, za] of [[y0, z0], [y0, z1]]) {
        const u = za*za - S0*za + 2*S0*ya - 2*ya*ya + 2;
        const Dx = S0*S0 - 4*u;
        if (Dx <= 0) continue;
        const dx = Math.round(Math.sqrt(Dx));
        if (dx*dx !== Dx || dx === 0) continue;
        const v = y0 * y1;
        for (const sx of [1, -1]) for (const sz of [1, -1]) {
          const xc = (S0 + sx * dx) / 2, zd = (S2 + sz * dz) / 2;
          if (!Number.isInteger(xc)) continue;
          if (xc*xc + zd*zd - S1*xc - S1*zd + 2*v + 2 !== 0) continue;
          // x行の2点が x0,x1。y行・z行と被らない条件は3行が互いに素な格子点であることが前提（ここでは省略）
          if (found < 15) console.log(`S=(${S0},${S1},${S2}) dy=${dy} dz=${dz} y=(${y0},${y1}) z=(${z0},${z1}) x=(${(S0+dx)/2},${(S0-dx)/2}) atom(y=${ya},z=${za}) E1(x=${xc},z=${zd})`);
          found++;
        }
      }
    }
  }
  console.log(`total integer solutions found: ${found}`);
}
main();
