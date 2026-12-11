// 1等対 (S0=S1=S, S2≠S) の comp0 条件の和空間探索
// comp0-hosting ⟺ [E2完全ペア: dx=±2dy + 値条件] ∧ [C220∩row2 に格子点]
// すべての組み合わせを直接チェック（導出と独立に、生の行で検証）
function main() {
  const B = 30; let hosting = 0, e2pair = 0, c220 = 0;
  for (let S = -B; S <= B; S++)
  for (let S2 = -B; S2 <= B; S2++) {
    if (S === S2) continue;
    for (let dx = -16; dx <= 16; dx++) {
      if (dx === 0 || (dx - S) % 2 !== 0) continue;
      for (let dy = -16; dy <= 16; dy++) {
        if (dy === 0 || (dy - S) % 2 !== 0) continue;
        for (let dz = -16; dz <= 16; dz++) {
          if (dz === 0 || (dz - S2) % 2 !== 0) continue;
          const x0=(S+dx)/2, x1=(S-dx)/2, y0=(S+dy)/2, y1=(S-dy)/2, z0=(S2+dz)/2, z1=(S2-dz)/2;
          const u=x0*x1, v=y0*y1, w=z0*z1;
          // E2 atoms: E2(x,y)=x^2-S2x+2S2y-2y^2-w+2=0, (x,y)∈row0×row1
          const e2atoms = [];
          for (const x of [x0,x1]) for (const y of [y0,y1])
            if (x*x - S2*x + 2*S2*y - 2*y*y - w + 2 === 0) e2atoms.push([x,y]);
          // E2完全ペア: 2原子で x行・y行とも完全
          const xs = new Set(e2atoms.map(a=>a[0])), ys = new Set(e2atoms.map(a=>a[1]));
          const hasPair = e2atoms.length >= 2 && xs.size === 2 && ys.size === 2;
          if (hasPair) e2pair++;
          // C220∩row2: E0(y_a, z_b)=0 が解を持つか
          let hasC = false;
          for (const y of [y0,y1]) for (const z of [z0,z1])
            if (z*z - S*z + 2*S*y - 2*y*y - u + 2 === 0) hasC = true;
          if (hasC) c220++;
          if (hasPair && hasC) {
            if (hosting < 10) console.log(`HOSTING: S=${S} S2=${S2} dx=${dx} dy=${dy} dz=${dz} rows x=(${x0},${x1}) y=(${y0},${y1}) z=(${z0},${z1}) e2=${JSON.stringify(e2atoms)}`);
            hosting++;
          }
        }
      }
    }
  }
  console.log(`one-pair: E2-complete-pair unions=${e2pair}, C220-hit unions=${c220}, BOTH=${hosting}`);
}
main();
