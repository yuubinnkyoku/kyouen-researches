// ---------------- S2: (probe — NU (primUnion size) per branch for e17 memory model) ----------------
console.log('=== S2: probe: NU / classes / D for memory-model cap selection ===');
for (const key of ['pos(471745,99793)', 'pos(2026009,53353)', 'neg(1338397,1020548)', 'pos(313921,113797)', 'pos(301729,60817)']) {
  const bm = branchModels.get(key);
  if (!bm) { console.log(`  PROBE ${key}: NOT FOUND`); continue; }
  const classes = e13EnumClasses(bm);
  const primUset = new Set();
  for (let i = 0; i < classes.length; i++) for (const l of e13Prims(classes[i].N)) primUset.add(l);
  const NU = primUset.size;
  const bytesPerSlot = NU * 16 + 16;
  console.log(`  PROBE ${key}: classes=${classes.length} NU=${NU} D=${bm.D} slotBytes=${bytesPerSlot} maxLamFor750MB=${Math.floor(750 * 1024 * 1024 / bytesPerSlot) * 1024}`);
}
console.log(`E15_TOTAL_BAD=${BAD}`);
