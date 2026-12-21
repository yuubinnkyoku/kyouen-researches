// 1等対 comp0 の正しい条件: [∃E2原子] ∧ [C220-hit] を和空間で広く探索
function main() {
  const B = 40; let both = 0, e2only = 0, conly = 0;
  const samples = [];
  for (let S = -B; S <= B; S++)
  for (let S2 = -B; S2 <= B; S2++) {
    if (S === S2) continue;
    for (let dx = -20; dx <= 20; dx++) {
      if (dx === 0 || (dx - S) % 2 !== 0) continue;
      for (let dy = -20; dy <= 20; dy++) {
        if (dy === 0 || (dy - S) % 2 !== 0) continue;
        for (let dz = -20; dz <= 20; dz++) {
          if (dz === 0 || (dz - S2) % 2 !== 0) continue;
          const x0=(S+dx)/2, x1=(S-dx)/2, y0=(S+dy)/2, y1=(S-dy)/2, z0=(S2+dz)/2, z1=(S2-dz)/2;
          const u=x0*x1, w=z0*z1;
          let hasE2 = false;
          for (const x of [x0,x1]) for (const y of [y0,y1])
            if (x*x - S2*x + 2*S2*y - 2*y*y - w + 2 === 0) hasE2 = true;
          let hasC = false;
          for (const y of [y0,y1]) for (const z of [z0,z1])
            if (z*z - S*z + 2*S*y - 2*y*y - u + 2 === 0) hasC = true;
          if (hasE2) e2only++;
          if (hasC) conly++;
          if (hasE2 && hasC) {
            both++;
            if (samples.length < 12) samples.push(`S=${S} S2=${S2} dx=${dx} dy=${dy} dz=${dz} x=(${x0},${x1}) y=(${y0},${y1}) z=(${z0},${z1})`);
          }
        }
      }
    }
  }
  console.log(`E2-unions=${e2only} C220-unions=${conly} BOTH=${both}`);
  samples.forEach(s => console.log(s));
}
main();
