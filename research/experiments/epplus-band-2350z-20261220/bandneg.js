// bandneg.js - ep+ band universal sign (2350z fast lane s11)
// Conventions: K2748/K2749/K2750 (fjladder / mono-edgesign kits), exact:
//   g(x) = cos x + sin x;  f(x) = sin x - cos x  (f' = g, g' = -f)
//   fi = 2k - 4 - 2j;  member_r(th) = g(2r*th) + f(fi*th)
//   ep+ window th in (pi/(4k-4), pi/(4k-5));  ep+ box = f(2k*th) + g(2k*th)
//   ep- window th in (pi/(4k-3), pi/(4k-4));  ep- box = g(2*th) + g(2k*th)
//   h = member - box;  conditional iff h has a root in the OPEN window.
//   c = k - r (member index);  valid: 1 <= r <= k-1, 2r != fi (c != j+2).
// Modes [0]..[6]; deterministic (no randomness, no Date).
'use strict';
const PI = Math.PI;
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const fiOf = (j, k) => 2 * k - 4 - 2 * j;
const member = (j, k, r, th) => g(2 * r * th) + f(fiOf(j, k) * th);
const boxP = (k, th) => f(2 * k * th) + g(2 * k * th);
const boxM = (k, th) => g(2 * th) + g(2 * k * th);
const hP = (j, k, r, th) => member(j, k, r, th) - boxP(k, th);
const hM = (j, k, r, th) => member(j, k, r, th) - boxM(k, th);
const thLoP = k => PI / (4 * k - 4);
const thHiP = k => PI / (4 * k - 5);
const thLoM = k => PI / (4 * k - 3);
const thHiM = k => PI / (4 * k - 4);
// T1(c; th) = sin(c*th) * g(x' - c*th),  x' = 2k*th - pi/2   (member-dependent part)
// T2(th)   = sin((j+2)*th) * g((j+2)*th - x')                  (member-INDEPENDENT part)
const T1 = (n, k, th) => Math.sin(n * th) * g(2 * k * th - PI / 2 - n * th);
const T2 = (j, k, th) => Math.sin((j + 2) * th) * g((j + 2) * th - (2 * k * th - PI / 2));
const valid = (j, k, r, th) => r >= 1 && r <= k - 1 && 2 * r !== fiOf(j, k);
const fmt = x => {
  const s = x.toExponential(6);
  return s === '-0.000000e+0' || s === '0.000000e+0' ? '0.000000e+0' : s;
};

let out = [];
const say = (...a) => { const s = a.join(' '); out.push(s); console.log(s); };

// --------- [0] PIVOT identity ----------
function mode0() {
  say('== mode [0] DECOMP identity: h^+_c(th) === 2*(T1(c) - T2) for ALL valid c ==');
  say('   T1(c) = sin(c*th)*g(x\'-c*th) [member part], T2 = sin((j+2)*th)*g((j+2)*th-x\') [fixed part]');
  let maxd = 0, cnt = 0;
  for (let j = 0; j <= 6; j++) for (let k = j + 3; k <= 40; k++) {
    for (let c = 1; c <= k - 1; c++) {
      if (c === j + 2) continue; // excluded member (2r = fi)
      const r = k - c; if (!valid(j, k, r)) continue;
      for (let i = 1; i <= 8; i++) {
        const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 9;
        const d = Math.abs(hP(j, k, r, th) - 2 * (T1(c, k, th) - T2(j, k, th)));
        if (d > maxd) maxd = d; cnt++;
      }
    }
  }
  say('grid points: ' + cnt + ', max |h^+ - 2(T1(c)-T2)| = ' + fmt(maxd));
  say('DECOMP identity: ' + (maxd < 1e-12 ? 'OK' : 'FAIL'));
  // also confirm the excluded member is exactly c = j+2 (2r = fi), for all j,k
  let bad = 0;
  for (let j = 0; j <= 20; j++) for (let k = j + 3; k <= 100; k++)
    for (let c = 1; c <= k - 1; c++) {
      const r = k - c;
      if (2 * r === fiOf(j, k) && c !== j + 2) bad++;
      if (2 * r !== fiOf(j, k) && c === j + 2) bad++;
    }
  say('excluded member is exactly c = j+2 for all (j,k,c): ' + (bad === 0 ? 'OK' : 'FAIL (' + bad + ')'));
}

// ---------- [1] BAND census ----------
function mode1() {
  say('== mode [1] BAND census: h+ < 0 on open ep+ window for all 1 <= c <= j+1 ==');
  say('(exception (j,k,c) = (0,3,1): expect h_lo < 0 < h_hi)');
  let maxh = -1e9, worst = '', excOK = true, n = 0;
  for (let j = 0; j <= 8; j++) for (let k = j + 3; k <= 600; k++) {
    for (let c = 1; c <= j + 1; c++) {
      const r = k - c; if (!valid(j, k, r)) { excOK = false; say('INVALID band member ' + [j,k,c]); }
      const isExc = (j === 0 && k === 3 && c === 1);
      if (isExc) {
        const lo = hP(j, k, r, thLoP(k)), hi = hP(j, k, r, thHiP(k));
        if (!(lo < 0 && hi > 0)) { excOK = false; say('exception endpoint FAIL ' + [lo, hi]); }
        continue;
      }
      for (let i = 0; i <= 96; i++) {
        const th = i === 0 ? thLoP(k) * (1 + 1e-12) : i === 96 ? thHiP(k) * (1 - 1e-12)
          : thLoP(k) + (thHiP(k) - thLoP(k)) * i / 96;
        const h = hP(j, k, r, th); n++;
        if (h > maxh) { maxh = h; worst = 'j=' + j + ',k=' + k + ',c=' + c + ',i=' + i; }
      }
    }
  }
  say('evaluations: ' + n + ', max h^+ over non-exception band = ' + fmt(maxh) + ' at ' + worst);
  say('BAND-NEG (h^+ < 0 everywhere): ' + (maxh < 0 ? 'OK' : 'FAIL'));
  say('exception (0,3,1) h_lo < 0 < h_hi: ' + (excOK ? 'OK' : 'FAIL'));
}

// ---------- [2] E+ universal census (edge-sign vs root scan) ----------
function rootScan(hfn, lo, hi, N) {
  // sign change between consecutive sampled points INCLUDING the window endpoints:
  // a strict sign change h(a)<0<(b) certifies a root in the OPEN interval (lo,hi),
  // catching roots in the boundary slivers that interior-only scans miss.
  let prev = hfn(lo);
  for (let i = 1; i <= N; i++) {
    const th = lo + (hi - lo) * i / (N + 1);
    const h = hfn(th);
    if (Math.abs(h) < 1e-13) return true;
    if (prev * h < 0) return true;
    prev = h;
  }
  return prev * hfn(hi) < 0;
}
function mode2() {
  say('== mode [2] K+ universal census: edge-sign (h_lo<0<h_hi) vs root scan ==');
  say('   root scan includes endpoint sign changes (roots in boundary slivers are caught)');
  say('   degenerate member (j,r)=(0,1) (shared-boundary value identically 0) excluded on BOTH windows, see mode 5');
  let mmP = 0, mmM = 0, cntP = 0, cntM = 0, deg = 0;
  let mgLo = 1e9, mgHi = 1e9; // min margins: -h_lo over h_lo<0, h_hi over h_hi>0 (counted members)
  for (let j = 0; j <= 6; j++) for (let k = j + 3; k <= 120; k++) {
    for (let r = 1; r <= k - 1; r++) {
      if (!valid(j, k, r)) continuf��\
��[��Y�
�OOH	���OOHJH�Y����B�[�H�ۜ��H
����
�JKHH
���T
�JN�ۜ�\�H�	��H��ۜ���H�����[�O�
���
K�
�KT
�K�
N۝
��Y�
�
HY��HX]�Z[�Y��[�NY�
H�
HY�HHX]�Z[�Y�KJNY�
\�OOH��H�[T
���Y�
[THJH�^J	�\
�Z\�X]��I�
��
�	��I�
��
�	��I�
��
�	�\�I�
�\�
�	���I�
���
�	��I�
��]
�H
�	�OI�
��]
JJN�B�B�B���\H�[���
�L�LN��\�YX��[�\�H�[YHY[�X�[HO�Y�[�\�]K��\[���[�
B�Y�
�OOH	���OOHJH��۝[�YN�B��ۜ��HJ����J�JKHHJ���SJ�JN�ۜ�\�H�	��H��ۜ���H�����[�O�J���
K�J�KSJ�K�
N۝J��Y�
�
HY��HX]�Z[�Y��[�NY�
H�
HY�HHX]�Z[�Y�KJNY�
\�OOH��H�[SJ���Y�
[SHHJH�^J	�\HZ\�X]��I�
��
�	��I�
��
�	��I�
��
�	�\�I�
�\�
�	���I�
���
�	��I�
��]
�H
�	�OI�
��]
JJN�B�B�B�B��^J	�\
ΈY[X�\��	�
�۝
�	�Z\�X]�\�	�
�[T
�	�O�J�[�]�\��[�	�
�
[TOOH�	�����	ѐRS	�JN�^J	�\N�Y[X�\��	�
�۝H
�	�Z\�X]�\�	�
�[SH
�	�O�	�
�
[SHOOH�	�����	ѐRS	�JN�^J	�Y�[�\�]H
�L�LJH��\Yۈ���[���Έ	�
�Y�
�	�
�M��L��[Y
I�N�^J	�[��[�X\��[��ݙ\���[�YY[X�\�ΈZ[�Z��H	�
�Y�˝�^ۙ[�X[
�H
�	�Z[��HH	�
�Y�K��^ۙ[�X[
�H
�	�
��X��Yۈ��\\�\�ۈ�Y�N�	�
�
X]�Z[�Y��Y�JH�YKNH�	�����	ѐRS	�H
�	�I�NB����KKKKKKKKKH��H^�\[ۈ�\�Y�X�][ۈ
�Y�[��][ۘ[[�\��[�HKKKKKKKKKKB��[��[ۈZԘ]
�
H��]\��КY�[�
�K�Y�[�

WN�H��۝[K[�K[����[��[ۈ�]Y
K�H��]\���V�H
���WH
���H
�V�WKV�WH
���WWN�B��[��[ۈ�]�X�K�H��]\���V�H
���WHH��H
�V�WKV�WH
���WWN�B��[��[ۈ�]][
K�H��]\���V�H
���KV�WH
���WWN�B��[��[ۈ�]]�K�H�Y�
��HOOH�H���	�]�	���]\����H����V�H
���WKV�WH
���WH��XV�H
���WKXV�WH
���WN�B��[��[ۈ�]�\
K�H��ۜ�HV�H
���WK�H��H
�V�WN��]\����LH����H��B��[��[ۈ�]�ܛJJH�]HV�KHHV�WN�Y�
H�H�H^�HH^N�H]�H��^��HN��[H
�H��ۜ�H�	H���H���H�H�ۜ��H�[���]\�����H��N�B��[��[ۈ�]���JH��ۜ��H�]�ܛJJN��]\����K����[��
H
�	���
���WK����[��
N�B��[��[ۈ�]X�K
H���X�[X[��[��Y�]�Y�\��[�
�[��]Y
B��ۜ��H�]�ܛJJN��ۜ��Y�H��H���ۜ�H�Y��[��H���N�ۜ��HL�
���Y�[�

�
N��ۜ�HH
�����WN�ۜ�\HH���HH	H��]\��
�Y��	�I��	��H
�\����[��
H
�	ˉ�
������[��
K�Y�\�

�	�	�K��X�J
NB���[�\��[H��WH�][ۘ[�ۜ�]�YH
K�HO�ܘ]Y
V�K��JK�]Y
V�WK��WB�Ӱ�6��7B�e7V"���"����&E7V"����%�Ғ�&E7V"����%�ҕӰ�6��7B�d�V����"�����6��7B2��&D�V���%�Ғ�&D�V���%�Ғ�&D�V���%�Ғ�&D�V���%�ҕӰ��WB���5������5�Ӱ�f�"�6��7B�b2���b�&D6������������b�&D6������������Т&WGW&�������Ӱ�Ӱ�gV�7F����e66�R��2����2&F����66� �&WGW&��&D�V���2��&D�V���2�Ӱ�Т��6����7V���������������&����&�������&ҳ2��&ҳ2��������EҐ���6�2��7V���������������&���&������&ҳ"��&ҳ"��gV�7F���6��b���������FW'f������U��&WGW&�26W'F�f�VB������Т6��7B��C��6��7BFW&������������&F������&����&�����WB����f�"��WBB��B���B�����&D�V�&D�V��������WBf2��f�"��WBB��B��"����B����f2��&�t��B�B���&WGW&�&DF�b��ֵ&B�f2�⒓��Ӱ�6��7B&V���������WB�&D�V�����f�"��WBB��B����B����&D�V�����WBf2��f�"��WBB��B��"���3�B���f2��&�t��B�B��&WGW&�&DF�b��ֵ&B�f2�⒓�Ӱ�6��7BWf�����6v������6v������vW"&�V�B���WW"&�V�@��WB2�ֵ&B���⓰�f�"��WB������Ӳ����2�&DFB�2��R"����FW&҇�����ֵ&B��FW&҇�������FW&҇�����Ғ���6��7B"�&V҇����&WGW&�6v���&DFB�2�"��&E7V"�2�"���Ӱ���6����7&V6��r�����U���R���"��Ss�����VVB������#�6��W"V�7W&W0�&WGW&��Wf���������Wf��������Ӱ�ЦgV�7F���6�4�b���������FW'f������U��6�2FV7&V6��rF�W&P�6��7B��C��6��7BFW&�����������WB�ֵ&B���⓲f�"��WBB��B���B����&D�V�&D�V�������WBf2��f�"��WBB��B��"���B���f2��&�t��B�B��&WGW&�&DF�b��ֵ&B�f2�⒓�Ӱ�6��7B&V���������WB�&D�V�����f�"��WBB��B�ӲB����&D�V�&D�V�������WBf2��f�"��WBB��B��"���#�B���f2��&�t��B�B��&WGW&�&DF�b��ֵ&B�f2�⒓�Ӱ�6��7BWf�����6v�����WB2�ֵ&B���⓲f�"��WB������Ӳ����2�&DFB�2��R"����\�JJH�ZԘ]
]\�JJV�K\�JJV�WJJN��ۜ��H�[J
N��]\���ۈ���]Y
��H��]�X���N�N�]\���]�[J�WKLJK]�[J�K
�JWN���XܙX\�[�Έ����HH[��B��[��[ۈ[�L�
H�^J	�OH[�H��H^�\[ۈ
���HH
�JH[��[��\�Y�X�][ۈ
�Y�[��][ۘ[
HOI�N��H[�
����L��MK�LL�N�HJ�K��[�
���K����M[K��LJB��ۜ�S�HZԘ]
��ۋL��
�ۊKRHHZԘ]
�M[�LLۈ
�ۊN���K��[�\��[��ۜ�][HH
KJHO�ܘ]][
V�KZԘ]
�Y�[�
JK[�JK�]][
V�WKZԘ]
�Y�[�
JK[�JWN�ۜ��[��H�[�]��S�RWJN����[�K��B��ۜ��[���H�[�]�][J�S�RWK�JN����[��K��B��ۜ��[���H�[�]�][J�S�RWK�JN����[��K��B��ۜ���̍�H���]�][J�S�RWK�JN�ۜ������H���]�][J�S�RWK�JN���HH��K��H
���K��HH��[�K��B��ۜ����H]��X��[�����̍�K���H]��X��[��������N�ۜ����[��H]���[J�[��ZԘ]
��[�JN�ۜ�H]��X�]�Y
������K���[��N�^J	��[�K��H[���
��]����[���JH
�	�	�
��]����[���WJH
�	�I�N�^J	��H[�\��[���
��]����JH
�	�	�
��]����WJH
�	�I�N�^J	��H[�\��[
X�[X[
N���
��]X��KL�H
�	�	�
��]X��WKL�H
�	�I�N�ۜ���H�]�\
�KZԘ]
�[�JH��^J	��H��\�Y�YY�	�
�
���	�����	ѐRS	�JN����HHH�\�
�H��\���MM�L�[��H
MM�L
W��HNNNL�M�L�����ۜ�̈HZԘ]
NNNL�M�L�N�^J	���HHH�\�
�H�\�Y�YY
MM���L��HK�NNL�M�N�	�
�
�]�\
̋ZԘ]
��[�JH�	�����	ѐRS	�JN����]ܛ���X�X��ۜ��H��
�H��H
���
�H��HH�
�X]��[�H��N�^J	ٛ�]ܛ���X�X���HH	�
��]
�
JNB����KKKKKKKKKH�H��و��\ۙ[��KKKKKKKKKB��[��[ۈ[�M

H�^J	�OH[�H�H��و��\ۙ[��
[[[Y[�\�H[�\]X[]Y\�\�Y[���ы�Y
HOI�N]�[�H�ۜ���H
�ۙ\��HO��Y�
X�ۙ
H��[�
����^J	��S�USӎ�	�
�\��N�HN��
JH	��[�
���JHۈ�[�\
��[����[HH	�L�[�
�̊N���[H��܈
]�H���H����H�ۜ��HH�

��HJN�܈
]HHN�HH��J��H�ۜ�H�
�H
�
T
�HH�
�JH
�H��N�ۜ�H�
��
�HH��HH�
������	�����K	ܘ][�	�
���WJN���	�����	�[H�[��H	�
���WJN���
��[O	�
���WJNB�B��^J	�JH	��[�
���JK[H[�
�̊K�[O�	�
�
�[�OOH�	�����	ѐRS	�JN�ۜ��H�[���
�H�\�H�[��\�
��[[XO�]H��[[XO�]B��܈
]�H��H����H�܈
]�H�
����H�����H�܈
]�HN��H�
�N����H�܈
]HHN�HHM��J��H�ۜ�H�
�H
�
T
�HH�
�JH
�H�M��ۜ�H�
��
�HH���ۜ��HHH�
��H
�
��H
�HY�
��H�H����H	���H�TH�	��[[XHϏL�	�
�ڋ��WJN�����	���H�	ؙ]HϏL�	�
�ڋ��WJN�B�Y�
�OOH�H����H�	���HH�	��[[XH�L�	�
�ڋ��WJN�����	���H�	ؙ]H�L�	�
�ڋ��WJN����H�	����L�	�
�ڋ��WJN�B�Y�
�OOHH	����H�H����H�	���HH�	��[[XH�LH	�
�ڋ��WJN�����	���H�	ؙ]H�LH	�
�ڋ��WJN����H�	����LH	�
�ڋ��WJN�B�Y�
�OOHH	���OOHJH�����	���H�	ؙ]H�LZ�LH	�
�ڋ��WJN�B�Y�
�OOHH	���OOH
H����H�	���HH�	��[[XH�LZ�L	�
�ڋ��WJN����	����TH�	ؙ]H�LZ�L	�
�ڋ��WJN�B�B�B�B��^J	��H�[[XKؙ]H�[��\�\��\�N�	�
�
�[�OOH��	�����	ѐRS	�JN�ۜ��HH�[���
�H�\�H�LK�LN�
�M�[���
H
���]JH��\�
�H�H��[[XJH�[��\�B��܈
]�H��H�����H�܈
]HHN�HHM��J��H�ۜ�H�
�H
�
T
�HH�
�JH
�H�M��ۜ�H�
��
�HH���HHH�H�
�H�ۜ��H
�H
�X]��[�
H
���H
���
N����X]��T��	����JHHX]��T��	��Z�H�X�܈	�
���WJNB��^J	��H�LK�LN�
�M�[���Y��]JH��\���H��[[XJN�	�
�
�[�OOH�H�	�����	ѐRS	�JN�ۜ���H�[���

H�L�LN�[�[JH�
HH
���\�[�K�����\�[�H�[��\�H
ϏM
B��܈
]�H��H�����H�܈
]HHN�HHM��J��H�ۜ�H�
�H
�
T
�HH�
�JH
�H�M��ۜ�H�
��
�HH��HH�
��ۜ��H
X]����
HHX]��[�
JH�
�
�X]����
HHX]��[�
JN��X]�[�
H�	�[��	�
���WJNB������X�HXܙX\�[��
��HL����N��[Y\�X�\�]�]]�H�X��܈
]�H��H�����H�܈
]HHN�HH�J��H�ۜ�H�
�H
�
T
�HH�
�JH
�H�N�ۜ���HO�
X]����
HHX]��[�
JH�
�
�X]����
HHX]��[�
JN����
�YKNJH��
K	ԈXܙX\�[��	�
���WJNB��^J	�
H�L�LN�[�[JH�
K�XܙX\�[�Έ	�
�
�[�OOH���	�����	ѐRS	�JN�ۜ���H�[���
JH�\�Y�YY�][ۘ[�ۜ�[�΂���M�M�K�
[�Ǩ�H[�K��H
K��K�KLK�N
HHM�M�B����]�\
ZԘ]
M
��Mۈ
��KZԘ]
MۋMۈ
��JH	�M�M�K�	�N���M�M��[����HM��K��O��
H�K��܈HK�LB����]�\
ZԘ]
M�
�ۋۈ
�ۊKZԘ]
ۋۈ
�ۊJH	�M��K���N�������H
����W��HL�K�H��\�
�N�
L�K�JW��HM�M�K̍H������]�\
ZԘ]
M�M�[��[�KZԘ]
��[�JH�	�L�K�O��\���N��H����Ǩ�K��K�LH�����]�\
ZԘ]
��ۋL��KZԘ]
���ۊJH	�O�����N�^J	�JH�\�Y�YY�][ۘ[�ۜ�[��
M�M�K�M��K��L�K�O��\��O����N�	�
�
�[�OOH���	�����	ѐRS	�JN�ۜ��H�[���
�H[��[�[�ܛ���X�X���XHRT��ԋ\�[H��[�������H�
�LJ]�H
����
��J]�HH�[�
��J]�HH�����B���Y�
��J]�HK����H����
��J]�HH�����
�XHHH�[�H���HK̊B�����HN���[���X�H
���
��J]�H����B����H�HN���[�Y�[�\�]\����\�\����HHH�[��H��������[��H
�[��
�����W��HH
��[����H
�[�
K̊JB���[�N����\�
�HH�����HH�\�
�K\�\�
�H
��H
B��܈
]�H��H����H�܈
]�H�
����H�����HY�
�OOH	���OOH�H�۝[�YN�܈
]�HN��H�
�N����H�ۜ��H�H��Y�
]�[Y
���JH�۝[�YN�ۜ��HH�
�
��H�N�ۜ��H
����
�JN���	���	�
�ڋ��JNY�

�
�JH
��HH�
H�ۜ���H�
�X]����
�
�JH
��HH�
�X]�����N���H��
�YKLL�	���L������[�	�
�����JNY�
�OOH
H��Y�[�\�]H��[�
L
N��\�\���X���[�HH�[��H��������OOHK	ڏL�[�\�ۛH�LH	�
�ڋ��JN�ۜ��\�HHHX]��[��HHX]�����N��X]�X���H�\�
HYKLL�	ڏL���Y�ܛH	�
�ڋ��JN���\�	ڏL�\�	�
�ڋ��JN��H
�X]��[��
��H�K	��[��ό	�
�����JNH[�H����	؛�[�	�
�ڋ��JNB�H[�H����H	�[�H��[��ϏM	�
�����JN���X]��T��H�
�X]�����H
�YKLL�	����\��L����	�
�ڋ��JN��X]��T��H�
�X]����H��H	��\���\���NB�B�B��^J	��H[��[�[�ܛ���X�X��
RT��ԋ\�[H��[�����[��\�N�	�
�
�[�OOH��	�����	ѐRS	�JN�^J	��[��\ۙ[��[�][ۜΈ	�
��[�
NB����KKKKKKKKKH�WH�P��R����#��FVvV�W&FR3��V�&W"�&�F�v��F�w2����������ЦgV�7F�����FSR����6��s����FR�U�dĔ=-H聨������Ā���ā�����Ȥ���ٕȁ�����ѥ��������%Q!H�ݥ���܀�����(��ͅ䠜���չ��Ք�������Ʌє��������͡�ɕ����չ����م�Ք�ɍ�̠���ȥܤ�ɍ�́܀����������Ȥ����Ĥ���(��ͅ䠜������聡}���􁘠�ԼȤ����ԼȤ�����������ɕ�ͥ������}����������ѥ����䰁4�������������������ݥ���ܜ��(��ͅ䠜������聡}����������ѥ����䀡�����Ȁ�ɍ�́ܰ������ȁͥ���ܤ��ɍ�́ܤ����͕�4����������̰����Ф������������������ݥ���ܜ��(����Ё��ᱼ��Ŕ䰁��ᡤ��������܀�Ŕ䰁�������(����Ȁ���Ё����쁬�������쁬�����(��������ЁԀ�A$����Ѐ������̤�(��������Ё���􁘠ĸԀ��Ԥ�����ȸԀ��Ԥ�(��������Ё����4�������İ�ѡ1�4�����(��������5�Ѡ���̡�����������Ŕ��Ȥ�������(���������������ᱼ����ᱼ�􁱽�(��������Ё����4�������İ�ѡ!�4�����(��������5�Ѡ���̡��Cz) > maxhi) maxhi = Math.abs(hiD);
  }
  say('ep- k=4..2000: h_lo max = ' + fmt(maxlo) + ' (all < 0: ' + (maxlo < 0 ? 'OK' : 'FAIL') + '), |h_hi| max = ' + fmt(maxhi) + ' (==0: ' + (maxhi < 1e-14 ? 'OK' : 'FAIL') + '), formula matches: ' + (bad === 0 ? 'OK' : 'FAIL'));
  // full-window scan k=4..600
  let maxh = -1e9;
  for (let k = 4; k <= 600; k++) for (let i = 1; i <= 96; i++) {
    const th = thLoM(k) + (thHiM(k) - thLoM(k)) * i / 97;
    const h = hM(0, k, 1, th);
    if (h > maxh) maxh = h;
  }
  say('ep- full-window scan (k=4..600, 96 pts): max h = ' + fmt(maxh) + ' -> never conditional: ' + (maxh < 0 ? 'OK' : 'FAIL'));
  // ep+ side: closed-form identity at theta_lo = w/2 (shared boundary):
  //   member = g(w) + f((k-2)w) = (cos w + sin w) + (cos w - sin w) = 2cos w   [uses (k-2)w = pi/2 - w]
  //   box    = f(kw) + g(kw) = 2 sin(kw) = 2 cos w                            [uses kw = pi/2 + w]
  let maxAbsLo = 0, bad2 = 0;
  for (let k = 4; k <= 2000; k++) {
    const w = PI / (2 * k - 2);
    const memberV = g(w) + f((k - 2) * w);
    const boxV = 2 * Math.sin(k * w);
    if (Math.abs(memberV - boxV) > 1e-12) bad2++;
    const loD = Math.abs(hP(0, k, 1, thLoP(k)));
    if (loD > maxAbsLo) maxAbsLo = loD;
  }
  say('ep+ k=4..2000: |h_lo| max = ' + fmt(maxAbsLo) + ' (==0: ' + (maxAbsLo < 1e-14 ? 'OK' : 'FAIL') + '), closed-form 2cos w = 2cos w matches: ' + (bad2 === 0 ? 'OK' : 'FAIL'));
  let minh = 1e9;
  for (let k = 4; k <= 600; k++) for (let i = 1; i <= 96; i++) {
    const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 97;
    const h = hP(0, k, 1, th);
    if (h < minh) minh = h;
  }
  say('ep+ full-window scan (k=4..600, 96 pts): min h = ' + fmt(minh) + ' -> h > 0 inside, never conditional: ' + (minh > 0 ? 'OK' : 'FAIL'));
}

// ---------- [6] large-k spot checks ----------
function mode6() {
  say('== mode [6] large-k band spot checks ==');
  let maxh = -1e9, worst = '';
  for (const k of [1000, 10000, 100000, 1000000]) {
    for (let j = 0; j <= 3; j++) {
      for (const c of [1, 2, Math.min(j + 1, k - 1)]) {
        if (c > j + 1 || c < 1) continue;
        const r = k - c; if (!valid(j, k, r)) continue;
        for (let i = 0; i <= 16; i++) {
          const th = i === 0 ? thLoP(k) * (1 + 1e-9) : i === 16 ? thHiP(k) * (1 - 1e-9)
            : thLoP(k) + (thHiP(k) - thLoP(k)) * i / 16;
          const h = hP(j, k, r, th);
          if (h > maxh) { maxh = h; worst = 'j=' + j + ',k=' + k + ',c=' + c; }
        }
      }
    }
  }
  say('max h^+ = ' + fmt(maxh) + ' at ' + worst + ' -> ' + (maxh < 0 ? 'OK' : 'FAIL'));
}

const isWrite = process.argv.includes('write');
const modeArg = process.argv.slice(2).find(a => a !== 'write');
const modes = modeArg ? modeArg.split(',') : ['0', '1', '2', '3', '4', '5', '6'];
say('bandneg.js 2350z ep+ band universal sign - modes [' + modes.join(',') + ']');
for (const m of modes) {
  if (m === '0') mode0();
  else if (m === '1') mode1();
  else if (m === '2') mode2();
  else if (m === '3') mode3();
  else if (m === '4') mode4();
  else if (m === '5') mode5();
  else if (m === '6') mode6();
}
say('ALL DONE');
if (isWrite) {
  require('fs').writeFileSync(__dirname + '/outputs/bandneg-results.txt', out.join('\n') + '\n');
}
