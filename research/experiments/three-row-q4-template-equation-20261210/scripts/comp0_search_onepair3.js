// S0=S2≠S1 の comp0 条件: [C220-hit] ∧ [∃E1-atom] を広域探索
function main() {
  const B = 40; let both = 0, conly = 0, eonly = 0;
  const samples = [];
  for (let S = -B; S <= B; S++)       // S0=S2=S
  for (let S1 = -B; S1 <= B; S1++) {
    if (S1 === S) continue;
    const e = S1 - S;
    for (let dx = -20; dx <= 20; dx++) {
      if (dx === 0 || (dx - S) % 2 !== 0) continue;
      for (let dy = -20; dy <= 20; dy++) {
        if (dy === 0 || (dy - S1) % 2 !== 0) continue;
        for (let dz = -20; dz <= 20; dz++) {
          if (dz === 0 || (dz - S) % 2 !== 0) continue;
          const x0=(S+dx)/2, x1=(S-dx)/2, y0=(S1+dy)/2, y1=(S1-dy)/2, z0=(S+dz)/2, z1=(S-dz)/2;
          const u=x0*x1, v=y0*y1, w=z0*z1;
          // C220-hit: E0(y_a, z_b)=0 が解を持つ（z_b はどちらでもよい）
          let hasC = false;
          for (const y of [y0,y1]) for (const z of [z0,z1])
            if (z*z - S*z + 2*S*y - 2*y*y - u + 2 === 0) hasC = true;
          // E1-atom: E1(x,z)=x^2+z^2-S1x-S1z+2v+2=0
          let hasE = false;
          for (const x of [x0,x1]) for (const z of [z0,z1])
            if (x*x + z*z - S1*x - S1*z + 2*v + 2 === 0) hasE = true;
          if (hasC) conly++;
          if (hasE) eonly++;
          if (hasC && hasE) {
            both++;
            if (samples.length < 15) samples.push(`S=${S} S1=${S1} dx=${dx} dy=${dy} dz=${dz} x=(${x0},${x1}) y=(${y0},${y1}) z=(${z0},${z1})`);
          }
        }
      }
    }
  }
  console.log(`S0=S2: C220-unions=${conly} E1-unions=${eonly} BOTH=${both}`);
  samples.forEach(s => console.log(s));
}
main();
