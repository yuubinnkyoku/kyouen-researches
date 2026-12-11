// パターン {0,0,2} と {1,1,0} の和空間整数探索（S0=0 正規化は使えない→全S探索）
// 直接: S0,S1,S2 (distinct), 各行2点、を全探索する代わりに和空間で
// {0,0,2}: E0 atoms (y_a,z_b),(y_a',z_b') 完全マッチング、u=K(y_a,z_b)、E2(x_c,y_d)=0
//   (i): dz(S2-S0) = -2dy(S0-S1)  [matching1]
//   x行: x0,x1 = (S0±dx)/2, dx^2 = S0^2-4u
//   E2: x_c^2 - S2 x_c + 2 S2 y_d - 2 y_d^2 - w + 2 = 0, w = (S2^2-dz^2)/4
function main() {
  const B = 24; let f002 = 0, f110 = 0;
  for (let S0 = -B; S0 <= B; S0++)
  for (let S1 = -B; S1 <= B; S1++)
  for (let S2 = -B; S2 <= B; S2++) {
    if (S0===S1||S1===S2||S0===S2) continue;
    for (let dy = -2*B; dy <= 2*B; dy++) {
      if (dy===0 || (dy-S1)%2!==0) continue;
      for (let dz = -2*B; dz <= 2*B; dz++) {
        if (dz===0 || (dz-S2)%2!==0) continue;
        // matching1: dz(S2-S0) + 2dy(S0-S1) = 0
        if (dz*(S2-S0) + 2*dy*(S0-S1) !== 0) continue;
        const y0=(S1+dy)/2, y1=(S1-dy)/2, z0=(S2+dz)/2, z1=(S2-dz)/2;
        const v = y0*y1, w = z0*z1;
        // u from (y0,z0)
        const u = z0*z0 - S0*z0 + 2*S0*y0 - 2*y0*y0 + 2;
        const Dx = S0*S0 - 4*u;
        if (Dx <= 0) continue;
        const dx = Math.round(Math.sqrt(Dx));
        if (dx*dx !== Dx || dx===0 || (dx-S0)%2!==0) continue;
        const x0=(S0+dx)/2, x1=(S0-dx)/2;
        // {0,0,2}: E2(x_c, y_d) = 0, x_c∈{x0,x1}, y_d∈{y0,y1}
        for (const xc of [x0,x1]) for (const yd of [y0,y1]) {
          if (xc*xc - S2*xc + 2*S2*yd - 2*yd*yd - w + 2 === 0) {
            if (f002<8) console.log(`002: S=(${S0},${S1},${S2}) rows x=(${x0},${x1}) y=(${y0},${y1}) z=(${z0},${z1}) atom2=(x=${xc},y=${yd})`);
            f002++;
          }
        }
        // {1,1,0}: E1 atoms が (i') を満たすか: dx(S0-S1)+dz(S2-S1)=0
        if (dx*(S0-S1) + dz*(S2-S1) !== 0) continue;
        // v from E1(x_a,z_a): v = (-x_a^2-z_a^2+S1x_a+S1z_a-2)/2
        for (const xa of [x0,x1]) for (const za of [z0,z1]) {
          const num = -xa*xa - za*za + S1*xa + S1*za - 2;
          if (num % 2 !== 0) continue;
          if (num/2 !== v) continue;
          // E0 atom: z_d^2 - S0 z_d + 2 S0 y_c - 2 y_c^2 - u + 2 = 0
          for (const ycc of [y0,y1]) for (const zd of [z0,z1]) {
            if (zd*zd - S0*zd + 2*S0*ycc - 2*ycc*ycc - u + 2 === 0) {
              if (f110<8) console.log(`110: S=(${S0},${S1},${S2}) rows x=(${x0},${x1}) y=(${y0},${y1}) z=(${z0},${z1}) E1atom=(x=${xa},z=${za}) E0atom=(y=${ycc},z=${zd})`);
              f110++;
            }
          }
        }
      }
    }
  }
  console.log(`{0,0,2} solutions: ${f002}, {1,1,0} solutions: ${f110}`);
}
main();
