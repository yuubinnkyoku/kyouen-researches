# K8281: S-side dual view — census to 1e9 (6 new mult classes), Euler product G, E(S) model error

- **status**: verified-computation (census checkpoints, Theorem A identity, new mult-class first occurrences: exact integer verification by complete enumeration; G: high-precision computation with z-independence check; E(S): exact census-minus-model differences)
- **type**: computational-law + constant-identification + refutation
- **parent**: K8268, K8269
- **relation**: extends K8269 census 9e7 -> 1e9; confirms K8269 mult=14 first occurrence; tests K8268 model against exact T(S) at 7 points; refutes candidate identity 2*mu*rho_inf = G
- **artifact**: research/experiments/three-row-q4-s-side-dual-20261231/
- **date**: 2026-12-31 (0520z fast lane)

## Claim 0 (headline): six new mult classes certified below 1e9

The complete enumeration to Smax = 1e9 (no span skipped) certifies the
FIRST OCCURRENCES of six mult classes absent from all prior exact data
(K8269 census stopped at 9e7, maxMult 64; search-lane certifications
covered 11, 14, 17, 22 only):

```
mult  27  first @ s = 355,174,883   (4 spans <= 1e9)
mult  30  first @ s = 817,162,480   (2 spans)
mult  54  first @ s = 916,452,765   (1 span)
mult  72  first @ s = 377,204,775   (5 spans)
mult  96  first @ s = 340,313,347   (12 spans)
mult 128  first @ s = 771,252,495   (1 span)  -> maxMult jumps 64 -> 128
```

Certified absences below 1e9: mult = 11 (consistent with the K8269
certified first occurrence 11 @ 2.18e12), 17, 22. The mult=14 first
occurrence s = 146,335,776 (K8269, targeted search) is independently
CONFIRMED by complete enumeration, with 9 spans <= 1e9.

## Claim 1 (exact census, Theorem A gate)

For the 3xM q=4 comp2 census `T(S) = sum_{3<=s<=S} mult(s)`, the exact
root-sieve engine (census_v3.js, 3-limb base-2^20 arithmetic, split
mulmod) computes, with the Theorem A identity `H(S) = 2T(S) + P(S)`
verified per-s (identFails = 0) and all K8269 checkpoints reproduced
exactly:

| S | T(S) | N(S) | H(S) | P(S) |
|---|------|------|------|------|
| 1e6 | 247880 | 130262 | 495767 | 7 |
| 1e7 | 2479507 | 1199055 | 4959022 | 8 |
| 3e7 | 7439578 | 3474968 | 14879165 | 9 |
| 9e7 | 22317248 | 10090622 | 44634506 | 10 |
| 1e8 | 24797494 | 11178326 | 49594998 | 10 |
| 3e8 | 74391781 | 32528424 | 148783572 | 10 |
| 1e9 | 247971469 | 105084290 | 495942949 | 11 |

(1e8, 3e8, 1e9 are NEW checkpoints first computed in this session —
the K8269 ladder stopped at 9e7. At 1e8: maxMult still 64 (4 spans),
no new mult class in (9e7, 1e8]. At 3e8: complete enumeration
independently confirms the K8269 certified first occurrence mult=14
@ s = 146,335,776 (previously certified by targeted search
mult_first.js; n = 2^3*17^6*73*1519129), with 2 spans <= 3e8; maxMult
still 64 (49 spans). At 1e9: six new classes (Claim 0), maxMult 128.

Verification layers: (i) per-s agreement with factor_mult.js over all
99,998 spans at 1e5 (0 mismatches); (ii) checkpoint identity with
published K8269 values; (iii) per-s Theorem A identity; (iv) th3 check
(Pell spans hit the middle class, nothing else does); (v) engine
independence (census_v3 is a from-spec rewrite after an environment
reset, not a copy of factor_mult.js).

## Claim 2 (Euler product constant G)

The Euler product

```
G = prod_p (1 - chi8p(/p)^((m�
�
HHK�
HH��M��M�LLLL����\��Z[�\[�[��YKLL�]�HYM��YM��YN
�[��][ۈ�YKLL
K��\�X[�ۜ�[�ΈW��NHL�M��LM�W��KMHL���NL̍N
K�N
HH�J��\��K��\���ۙ�\�YY�K�KLL�������Y�]][ۊ�����]J����[��H�MNM�MOHˈ�\��NLNL��͈
��	Hو��]J����[��K�]\�\�X�]�X�][ێ�\��KY��[����۝�X�][ۜ�
]�X\��[��Y[�ۊH8�%���ݙY�B��[�Y]HY[�]H\�XY��]�[XZ[���[�\�H�ݙ[�\�[\�X�܈H�\�����L�]�[
�X�ܙY�܈�]\�H�ۜ�[��ܚ�J���[�
�W���B��܈]�[��[��Y[��H��Y��XX�W��H�H
�K̊[���HB��M�H[�ZY[�H�\�[�\��]\��X�H�Z[�\[�[��B���M͋��Z[�\[�[��H�[���]X�Hܛۙ���[�X�܎�ۛHB�\�X�\�X[\�[H�X��وW��H�[�������Z[H�
J�HH
�HHJ�H[�[\��܊B���]H���[�[]X�[�[J�H
[��]H��ܘ[N����Y�ܛB�K��O����M���
N����
�HJ�HJ�HK���KK_KKKKK_KKKKK_KKKKK_KKKK_�YM�����M̋���NL����NK���KMH�YM���ML���M��K�M��L���M��L���KMH��M���MM���LNNK��L
�����L
�K���KMH�YM����M̍���M͌ˌMHL�NK�MHLˎNYKM��YN��M�M��M��ˌ�MH
�M���H
�K��KM���N��LM�H��L����͈L�Lˌ�͈N�KM��YNH��M�M�H��M���ˍ͍LNM��͍LK�M�KM���K��\��YKMJK�YۋX�[��[��
KK
�K
�KH��Y�YNJK�[ۛ�ۙH�Y�[����X[�X�^H
K���\�\�Y�Z[�]YNJK�B�[�[�\\�\���[]]�HYKM
YM�H[\�ݚ[����K��KM�
YM�K��K�YKM�
YN
K�ˎYKM�
YNJH[��[]]�K]�SH\�\ˈK�����[]\\��[�H���Y�ܛH]HYKN]�[�����[��[�H\��ۜ�
�[�ٙ\�X�JB��K�
����[��ۙ[H�[]��\�
��L�HHML���K�����U�T�H�Z]�B�
J��H	H[�[�[\���H8�%���\�H؝�[�\���[�8�%��[[�H�ܜ�\�ۘ�HX�H�[Y\�\��H�[
�H�X^
���X^�H�K�YM�K���\�[���Z[\�H[�\�؜�\��Y[�\�\��[ۉ���N][\�
JHH][\�ܚ]\�[ۈ[���[��]\��Y��\��Y�H
�M�N�[��XYوJHO��\�[�\������Z[�ܘ\�]�HML��M��
ZJHY�\��^[����[�ۛKH�SQH�[[��YB�ۙ[KT�[����ܙ\�Y�[�[����
H

�
H	H
H��X�YB�ܛۙ�ܙ\�H[�[�S��S�UH��8�%H[��[�H[��]H�\����[YH\�H�[�]��\��܈][��^���]H]�\�H[�[\����X���Y�HMKX�]�]][[�
\�X[���JK�ܛ���X�X��Y���Y�[�
��[��H��[��\�\�
���[\�Y�[ۂ��[Y\�Z\�X]�\�K�\��ێ��^H�S��H�[\�H8�%�]Y][[�[\�][\X�][ۜ����\�H�\��ۙH]�ܘ\�\˂�\��[\�S�TS�S�وH�H׌����L��[]H�[[X��\�YۈY�\��\�8�%H�[[X���\[��[�H�[��[�\��HH�Z]�B���[�[�YH]H�[YH�X^�\���XH]����X�K����
��̋X�]���ܘ\\��[�
���[X�^�X�[ۈZY����ܘ\��܂�ZY�H��̈
��H����N�\�HX]���܊ZY�LM͊K��ˈ�Z[�\[�[��H�X����[���]X�ܛۙ���[�X�ܜ�
L��\��ۈX�ݙJN�[�^\�ܛ���X�X��\�X[�ۜ�[��\�X�K����[���[��\�ۛY[��\�]��[��[[�Y�Y��[��\�\���X���[��]�\�H�YM�LYN�[����H�\�\�����Z[�]\���H�[������\\�[ZX��]\�L^LH[\H��\�S�ӓ�ӎ��\�X�����ۜ�[YY�[���Y�[ۋ\[�[���ܘ]���S�����]\�Z[�][ۈ\�H�Z[��ۙ\��^�\�]�H]]ܚ]K����Y�ܛK����Y[�\�RZ�Z\�K���[�Yܘ[�\�H�]Y���H�������K���K\�ݙY\�K�H\��KY�\�]�X�][ۈ\�]\�\�Xˈ�X�˜K؝Z[�H���[�
���\���[�[��[�����[�\�]Y\�X\�[��X�Y
K�