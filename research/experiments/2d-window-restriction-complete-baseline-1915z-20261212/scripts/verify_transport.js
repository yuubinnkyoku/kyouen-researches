// Transport verification: local file git blob SHA vs repo listing SHA
const fs = require('fs'), crypto = require('crypto');
const pins = fs.readFileSync('/home/user/kit_wr1915z/fetch_pins.txt','utf8').split('\n').filter(l=>l.trim());
const map = {}; // repo path -> sha
for (const l of pins) { const m = l.match(/^([0-9a-f]{40})\s+(.+)$/); if (m) map[m[2]] = m[1]; }
// add manual entries for files whose pin batch was lost (from repo dir listings)
const extra = {
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cal_77_14.json':'0aeea9a6d1842e5f2cc9af97c82c4cec42300957',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_7x12_18.json':'67f17a49e10a2fe75c21be23cabb64a8cec961f8',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_7x9_16.json':'eb1aa80eb928fba342d514fcdf9a161166fec0f8',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_8x9_17.json':'aded925d36526b53f06c3611e69602b983e62722',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/ext88_8x8_15.json':'9230c519201a769fb5727ed0e57d085bfe5bd480',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/extdiag_9x9_16.json':'a6924708ffab8e678198b85ba92abc7dbfaa2e2a',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_28x28.json':'7d2d035e598c81853f29f3b2cc2c4b706cc0bd76',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_29x29.json':'4b495fd93e75694ffe3d3b6a25cc3f3a6f78468d',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_30x30.json':'f02baba111cee10321f503e53acf723373ed077b',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_31x31.json':'220de1bff606af910b17d38597bd4e98fecce91f',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_32x32.json':'1a20c95ffdc26ae9cd55b9fd6a8364255505aff6',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_33x33.json':'a7f32b6ef884f9c254b2bc6d338fc8d072784715',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_34x34.json':'b01c3ea7d6f72278f8ad22bff04ea0b1a5723508',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_35x35.json':'f23ff605ef56a6123a6bcab00c65403e50ada09b',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_36x36.json':'eb6c3a2d2ed005098a2ecfc0ff07bf4e953d20df',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_37x37.json':'5c7301adeb34909b2af17401fd13ae95219d4795',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_38x38.json':'aab230ef5f462efb1870ec937643bb6fa26888fc',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_39x39.json':'01d1d3c90373822ee1a94d9cd506d6f91a05537d',
 'research/experiments/2d-diagonal-extras-20261212/output/extras_40x40.json':'381633fe75f294eec618bf95e038c7f759465555',
};
for (const a of [10,11,12,13,14,15,16,17]) {
  const shas={10:'43626be11ba88a88871d17966daad3a072dacf61',11:'da06582114bc183c704541df1bb8988b43256955',12:'2985b29d083ab71cdeaa8fc657be9dc8e4a2d3ab',13:'fa22ab8b8a3e5293e444386a62be5a3245dfd62e',14:'8e576f22d198ab1abf05ee3f92904a9b709e3b1d',15:'aabdd5f68c2a524848f90f51478820287dc95f7c',16:'3527a8f1565fb17824e1f193576cb99476473fbd',17:'2e60c15d822d40142ef471417c4169a2f9f4f5e2'};
  extra['research/experiments/2d-strips-sumbound-a6-20261212/output/extdiag_'+a+'x'+a+'_'+(a+7)+'.json']=shas[a];
}
Object.assign(map, extra);
// local path mapping
const L = (p)=>'/home/user/kit_wr1915z/pub/'+({
 'research/experiments/2d-strip-embed-1520z-20261212/output/improved_faces.json':'faces/faces_1520z_83.json',
 'research/experiments/2d-diagonal-chain-ext-1555z-20261212/output/faces_improved.json':'faces/faces_1555z_44.json',
 'research/experiments/2d-diagonal-chain-ext-1645z-20261212/output/verify_frontier2.json':'faces/faces_1645z_218.json',
 'research/experiments/2d-diagonal-chain-ext-1710z-20261212/output/faces_improved3.json':'faces/faces_1710z_28.json',
 'research/experiments/2d-chain-window-restriction-1735z-20261212/output/faces_improved4.json':'faces/faces_1735z_298.json',
 'research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/sw64_newfaces.json':'faces/faces_1830z_334.json',
 'research/experiments/2d-extras-window-restriction-1805z-20261212/output/wx_results.json':'faces/faces_1805z_30.json',
 'research/experiments/2d-strip-embed-1520z-20261212/output/boxes.json':'boxes/boxes_1520z_36.json',
 'research/experiments/2d-diagonal-chain-ext-1645z-20261212/output/boxes_29to51.json':'boxes/boxes_29to51.json',
 'research/experiments/2d-diagonal-chain-ext-1710z-20261212/output/boxes_52to58.json':'boxes/boxes_52to58.json',
 'research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/nesting_boxes_out.json':'boxes/nesting_boxes_1830z.json',
 'research/experiments/2d-diagonal-chain-ext-1555z-20261212/output/bbox_faces_run.txt':'boxes/bbox_faces_run_1555z.txt',
 'research/experiments/2d-chain-window-restriction-1735z-20261212/output/sw58_table.json':'tables/sw58_table.json',
 'research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/sw64_table.json':'tables/sw64_table.json',
 'research/experiments/2d-extras-window-restriction-1805z-20261212/output/audit_out.json':'tables/audit_out_1805z.json',
 'research/experiments/2d-diagonal-chain-ext-1710z-20261212/output/extdiag_58x58_65.json':'witnesses/extdiag_58x58_65.json',
 'research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/extdiag_64x64_71.json':'witnesses/extdiag_64x64_71.json',
 'research/experiments/2d-strip-embed-1520z-20261212/output/frontier_witnesses.json':'witnesses/frontier_witnesses_1520z.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cal_77_14.json':'witnesses/base_cal_77_14.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_7x12_18.json':'witnesses/base_cp5_7x12_18.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_7x9_16.json':'witnesses/base_cp5_7x9_16.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/cp5_8x9_17.json':'witnesses/base_cp5_8x9_17.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/ext88_8x8_15.json':'witnesses/base_ext88_8x8_15.json',
 'research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/inputs/extdiag_9x9_16.json':'witnesses/base_extdiag_9x9_16.json',
}[p] || (p.includes('/extdiag_')||p.includes('/extras_') ? 'witnesses/'+p.split('/').pop() : null));
let ok=0, bad=[];
for (const [rp, sha] of Object.entries(map)) {
  const lp = L(rp);
  if (!lp || !fs.existsSync(lp)) { bad.push('MISSING '+rp); continue; }
  const d = fs.readFileSync(lp);
  const h = crypto.createHash('sha1').update(Buffer.concat([Buffer.from('blob '+d.length+'\x00'), d])).digest('hex');
  if (h === sha) ok++; else bad.push('SHA-MISMATCH '+rp+' expected '+sha+' got '+h);
}
console.log('verified OK:', ok, 'of', Object.keys(map).length);
if (bad.length) { console.log('BAD:'); bad.forEach(b=>console.log(' ', b)); process.exit(1); }
