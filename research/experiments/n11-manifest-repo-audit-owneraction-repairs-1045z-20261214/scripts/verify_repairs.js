// verify_repairs.js - post-repair state verifier for the 2026-12-14 owner-action repairs
// (kit: n11-manifest-repo-audit-owneraction-repairs-1045z-20261214).
// Re-verifies that every repaired manifest/file on main is self-consistent:
// each manifest pin equals the sha256 of its referent file bytes.
// Requires: github_app connector. sha256 implementation inline, byte-identical
// in behavior to the canonical published sha256-inc.js (pin b0bd58b1...),
// FIPS self-test at startup; run twice to guard against read-path reassembly
// defects (see README read-path anomaly note).
(async (tools) => {
  function makeSha256Inc() {
    const K = [
      0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
    const w = new Array(64);
    function block(H, bytes, off) {
      for (let i = 0; i < 16; i++) w[i] = (bytes[off+i*4]<<24)|(bytes[off+i*4+1]<<16)|(bytes[off+i*4+2]<<8)|bytes[off+i*4+3];
      for (let i = 16; i < 64; i++) {
        const s0 = ((w[i-15]>>>7)|(w[i-15]<<25))^((w[i-15]>>>18)|(w[i-15]<<14))^(w[i-15]>>>3);
        const s1 = ((w[i-2]>>>17)|(w[i-2]<<15))^((w[i-2]>>>19)|(w[i-2]<<13))^(w[i-2]>>>10);
        w[i] = (w[i-16]+s0+w[i-7]+s1)|0;
      }
      let a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
      for (let i = 0; i < 64; i++) {
        const S1=((e>>>6)|(e<<26))^((e>>>11)|(e<<21))^((e>>>25)|(e<<7));
        const ch=(e&f)^(~e&g); const t1=(h+S1+ch+K[i]+w[i])|0;
        const S0=((a>>>2)|(a<<30))^((a>>>13)|(a<<19))^((a>>>22)|(a<<10));
        const maj=(a&b)^(a&c)^(b&c); const t2=(S0+maj)|0;
        h=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;
      }
      H[0]=(H[0]+a)|0;H[1]=(H[1]+b)|0;H[2]=(H[2]+c)|0;H[3]=(H[3]+d)|0;
      H[4]=(H[4]+e)|0;H[5]=(H[5]+f)|0;H[6]=(H[6]+g)|0;H[7]=(H[7]+h)|0;
    }
    return function (text) {
      const H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
      const buf=new Array(64); let bufLen=0,msgBytes=0; const n=text.length;
      for (let i=0;i<n;i++) {
        const prev=bufLen; const c=text.charCodeAt(i);
        if (c<0x80) buf[bufLen++]=c;
        else if (c<0x800) { buf[bufLen++]=0xc0|(c>>6); buf[bufLen++]=0x80|(c&63); }
        else if (c>=0xd800&&c<=0xdbff&&i+1<n&&text.charCodeAt(i+1)>=0xdc00&&text.charCodeAt(i+1)<=0xdfff) {
          const c2=text.charCodeAt(i+1); i++;
          const cp=0x10000+((c-0xd800)<<10)+(c2-0xdc00);
          buf[bufLen++]=0xf0|(cp>>18);buf[bufLen++]=0x80|((cp>>12)&63);buf[bufLen++]=0x80|((cp>>6)&63);buf[bufLen++]=0x80|(cp&63);
        } else { buf[bufLen++]=0xe0|(c>>12);buf[bufLen++]=0x80|((c>>6)&63);buf[bufLen++]=0x80|(c&63); }
        msgBytes+=bufLen-prev;
        if (bufLen>=64) { block(H,buf,0); const rem=bufLen-64; for(let j=0;j<rem;j++)buf[j]=buf[64+j]; bufLen=rem; }
      }
      const bitLen=msgBytes*8; buf[bufLen++]=0x80;
      if (bufLen>56) { while(bufLen<64)buf[bufLen++]=0; block(H,buf,0); bufLen=0; }
      while(bufLen<56) buf[bufLen++]=0;
      const lo=bitLen%4294967296, hi=Math.floor(bitLen/4294967296);
      buf[bufLen++]=(hi>>>24)&255;buf[bufLen++]=(hi>>>16)&255;buf[bufLen++]=(hi>>>8)&255;buf[bufLen++]=hi&255;
      buf[bufLen++]=(lo>>>24)&255;buf[bufLen++]=(lo>>>16)&255;buf[bufLen++]=(lo>>>8)&255;buf[bufLen++]=lo&255;
      block(H,buf,0);
      return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');
    };
  }
  const sha256 = makeSha256Inc();
  const vAbc = sha256('abc');
  if (vAbc !== 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad') throw new Error('SHA SELFTEST FAIL ' + vAbc);
  async function fetchText(path) {
    const r = await tools.github_app.get_file_contents({ owner: 'yuubinnkyoku', repo: 'kyouen-researches', path });
    const arr = (r && r.result && r.result.content) || (r && r.content) || r;
    let text = '';
    if (Array.isArray(arr)) { for (const e of arr) { if (e.resource && e.resource.text) text = e.resource.text; } }
    return text;
  }
  const checks = [];
  const check = (name, ok, detail) => checks.push({ name, ok, detail: detail || null });
  // A. e15: true pin present once in both manifests, malformed gone
  {
    const truePin = 'afe250a64a5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae';
    const malformed = 'afe250a64ea5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae';
    const B = 'research/experiments/e15-outofscope-judgment-20261210';
    const m1 = await fetchText(B + '/MANIFEST-sha256.txt');
    const m2 = await fetchText(B + '/MANIFEST.txt');
    check('A1 e15 MANIFEST-sha256 true pin x1', m1.split(truePin).length - 1 === 1);
    check('A2 e15 MANIFEST-sha256 malformed gone', !m1.includes(malformed));
    check('A3 e15 MANIFEST.txt true pin x1', m2.split(truePin).length - 1 === 1);
    check('A4 e15 MANIFEST.txt malformed gone', !m2.includes(malformed));
    const ref = await fetchText('research/experiments/e3-neither-patterns-20261209/output/run1/search-4.log');
    check('A5 referent hash == true pin', sha256(ref) === truePin);
  }
  // B. g-reconfig: files now hash to their manifest pins
  {
    const B = 'research/experiments/g-reconfiguration-census-20261209';
    const man = await fetchText(B + '/MANIFEST-sha256.txt');
    const readme = await fetchText(B + '/README.md');
    const g10 = await fetchText(B + '/scripts/g10.js');
    check('B1 g-reconfig README hash == pin 4073056e', sha256(readme) === '4073056e875c350843ff11e298374c3279e3657efa41b622a5cabb1c289226d8');
    check('B2 g-reconfig g10.js hash == pin c4447ca7', sha256(g10) === 'c4447ca7841a7c41e99bb12e1ee9a25b13015b777e00de06ac6d34ea6b347b63');
    check('B3 manifest still pins 4073056e/c4447ca7', man.includes('4073056e') && man.includes('c4447ca7'));
  }
  // C. hesse: 10 rows resolve at their manifest paths
  {
    const B = 'research/experiments/hesse-embedding-q-mod3-theorem-20261128';
    const man = await fetchText(B + '/MANIFEST-sha256.txt');
    const rows = man.split('\n').filter(l => /^[0-9a-f]{64}  .+$/.test(l));
    let ok = rows.length === 10;
    for (const row of rows) {
      const pin = row.slice(0, 64); const rel = row.slice(66);
      const t = await fetchText(B + '/' + rel);
      if (sha256(t) !== pin) ok = false;
    }
    check('C1 hesse 10/10 rows resolve with matching pins', ok);
  }
  // D. k1922: 5 repinned rows match file bytes
  {
    const B = 'research/experiments/k1922-box-2-2-9-20261209';
    const targets = [
      ['scripts/verify_grundy_mask_py.py', '6e9410c9cc1105270da8b0496741e662fb912a10041c9c8f6b97a69fc78ba950'],
      ['output/quad_classify_22m.log', 'd8eebfab39453b6379314394d1a2d810bf04e3419df1b8b849eabf591bae558b'],
      ['output/sbound_22m.log', '110d28082712ee99215ddf9352b74b48f756c2e53355b5a969ec8eeceb660489'],
      ['output/verify_cross3_237_335_2210.log', '5975c2cd8a53d83e9a0321803571a32915bb8ffbf94da3b2a6415a68a40a192d'],
      ['output/verify_tau_2_2_10.log', '08aa0c1ba10f06fbe7917a31fa27713348fb6cf52b33df5cfa1388d4d023bf1a'],
    ];
    let ok = true;
    for (const [rel, pin] of targets) {
      const t = await fetchText(B + '/' + rel);
      if (sha256(t) !== pin) ok = false;
    }
    check('D1 k1922 5/5 repinned rows match file bytes', ok);
  }
  // E. dimCircle: sidon rows in both manifests + nested README row
  {
    const B = 'research/experiments/dimensional-circle-kyouen-20261206';
    const newPin = {
      d6: 'e82448ec412a2de501cd71e7564ba54c5c05dc411fb7f09497d8daa4408720fc',
      d7: '0bb49a51bc7dae745a124aae142ac0aa7012ee5f3ef2e3581505033ee39961c8',
      d8: 'ed5ee5765545b3d63ab6a424709002769101c8b5f973e63968c7512787ceabd6',
      d9: 'a11154ae1b69a5f70b47940f18281b31b7e72f4cb6186b8a7b1c18a5c9aa28a7',
      d10: 'cf631b83cca01a893e518fbc7eec30102d84f6333c7a8d5c18efa9c5a14f51ac',
    };
    const root = await fetchText(B + '/MANIFEST-sha256.txt');
    const nested = await fetchText(B + '/output/MANIFEST-sha256.txt');
    let ok = true;
    for (const man of [root, nested]) {
      for (const d of ['d6','d7','d8','d9','d10']) {
        if (!man.includes(newPin[d] + ' *./output/sidon/sidon_' + d + '_witness.json')) ok = false;
      }
    }
    check('E1 dimCircle sidon rows correct in both manifests', ok);
    let wok = true;
    for (const d of ['d6','d7','d8','d9','d10']) {
      const t = await fetchText(B + '/output/sidon/sidon_' + d + '_witness.json');
      if (sha256(t) !== newPin[d]) wok = false;
    }
    check('E2 witness file hashes match new pins', wok);
    check('E3 nested banner gone', !nested.includes('successfully downloaded text file'));
    check('E4 nested README row repinned', nested.includes('4932112657d57a2a25e958dde01f1ea0262e9acd1418782992eec29521e44eb6 *./README.md'));
    const kitReadme = await fetchText(B + '/README.md');
    check('E5 kit README hash == 49321126', sha256(kitReadme) === '4932112657d57a2a25e958dde01f1ea0262e9acd1418782992eec29521e44eb6');
  }
  // F. e2-master: README row
  {
    const B = 'research/experiments/e2-master-equation-branches-20261209';
    const man = await fetchText(B + '/MANIFEST-sha256.txt');
    const t = await fetchText(B + '/README.md');
    check('F1 e2-master README row repinned', man.includes('4f3032d970a4cd72a2b236414edf1345e1db7eefaf0e9948a377c5157d4760af  README.md'));
    check('F2 e2-master README hash == 4f3032d9', sha256(t) === '4f3032d970a4cd72a2b236414edf1345e1db7eefaf0e9948a377c5157d4760af');
  }
  const failed = checks.filter(c => !c.ok);
  return { total: checks.length, failed: failed.length, checks };
})
