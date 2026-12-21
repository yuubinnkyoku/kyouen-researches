# PROOF — ep+ band の全称負号 (BAND-NEG) と系 E+/FLICKER

Session: 2350z 2026-12-20 (fast lane s11). K2748/K2749/K2750 規約を完全に
踏襲: F_j = { +g_{2r} + f_{2k-4-2j} }, r = 1..k-1, 2r != fi;
g(x) = cos x + sin x, f(x) = sin x - cos x (f' = g, g' = -f);
fi = 2k-4-2j; member = g(2r*th) + f(fi*th); ep+ window
th in (pi/(4k-4), pi/(4k-5)), box = f(2k*th) + g(2k*th); h^+ = member - box;
"conditional" iff h^+ has a root inside the OPEN window;
c = k - r (band member: 1 <= c <= j+1; excluded member: 2r = fi <=> c = j+2)。

すべて初等不等式のみの証明。各構成不等式・恒等式は bandneg.js
（mode 0-6）で機械検証（違反 0・2 回実行で byte 一致・決定的）。

## 補題 DECOMP [PROVED・全称・機械 1.11e-15]

ep+ 窓で x' := 2k*th - pi/2 とおくと（x' は th のアフィン増加関数）、

    h^+_c(th) = 2 [ T1(c; th) - T2(th) ]
    T1(c; th) = sin(c*th) * g(x' - c*th)
    T2(th)   = sin((j+2)*th) * g((j+2)*th - x')

証明。3 つの原子変換:

1. 2r*th = 2k*th - 2c*th = pi/2 + (x' - 2c*th) なので
   g(2r*th) = g(pi/2 + y) = cos y - sin y = g(-y) = g(2c*th - x')
   （y = x' - 2c*th・g(pi/2 + y) = g(-y) は定義展開）。
2. fi*th = 2k*th - (4+2j)*th = pi/2 + (x' - 2(j+2)*th) なので
   f(fi*th) = f(pi/2 + z) = cos z + sin z = g(z) = g(x' - 2(j+2)*th)。
3. box = f(2k*th) + g(2k*th) = g(x') + g(-x') = 2*cos(x')。

よって h^+ = g(2c*th - x') + g(x' - 2(j+2)*th) - 2*cos(x')。
g(x' - 2(j+2)*th) = g(-(2(j+2)*th - x')) = -f(2(j+2)*th - x') なので

    h^+ = g(2c*th - x') - f(2(j+2)*th - x') - 2*cos(x')。

積和公式2*sin(A)*g(B) = f(A+B) + g(A-B)（sin 和差・cos 和差の癴接展妋）で

    2*T1(c) = f(x') + g(2c*th - x')   [A = c*th, B = x' - c*th]
    2*T2    = g(x') + f(2(j+2)*th - x')   [A = (j+2)*th, B = (j+2)*th - x']

差を取カ���mQ3 T2] = f(x') - g(x') + g(2c*th - x') - f(2(j+2)*th - x')
= -2*cos(x') + g(2c*th - x') - f(2(j+2)*th - x') = h^+ ∎

注意: g は偶関数でない（g(-z) = cos z - sin z != g(z)）。したがって
「T2 = T1(j+2)」（除外メンバーで h ≡ 0 という解釈）は誤りであり、
本セッションで訂正した。除外メンバー c = j+2 では
h^+ = 2*sin(fi*th) - 2*sin(2k*th)（member = 2*sin(fi*th) に退化）で
恒等的に 0 ではない。DECOMP 恒等式自体は全 r（除外メンバー含む）で
純代数的に成立する。

## 窓の幾何（mode 4(a) で全点検証）

ep+ 窓 th in (pi/(4k-4), pi/(4k-5)) で:

- x'(th_lo)/th_lo = 2（x'(th_lo) = 2*th_lo・直接入力）。
- x'(th_hi)/th_hi = 5/2（x'(th_hi) = 5*pi/(2(4k-5)) = (5/2)*th_hi）。
- x'/th は th の連続関数なので開窓内 x'/th in (2, 2.5)。
- delta := x' - 2*th とおくと delta(th_lo) = 0・delta(th_hi) = th_hi/2、
  よって 0 < delta < v/2（v = th_hi = pi/(4k-5)）かつ 2*delta < th
  （2*delta < 2*(v/2) = v、かつ th > (2k-2.5)/(2k-2)*... 直接評価:
  2*delta = 2x' - 4*th = (4k*th - pi) - 4*th = (4k-4)*th - pi < 0 + ...
  実際 2*delta < th <=> (4k-5)*th < pi <=> th < v ✓）。

## 定理 BAND-NEG [PROVED・全称]

全 j >= 0, k >= j+3, 1 <= c <= j+1（band member・c = j+2 は除外メンバー）
について、例外 (j,k,c) = (0,3,1) を除き h^+_c < 0 が ep+ 開窓内で成立
（よって band member は決して条件付きにならない）。
例外 (0,3,1) は h_lo < 0 < h_hi で条件付き（mode 3 で BigInt 認証）。

証明。gamma := x' - c*th, beta := (j+2)*th - x' とおくと
h^+/2 = sin(c*th)*g(gamma) - sin((j+2)*th)*g(beta)。
key 事実: (j+2)*th < pi/2（(j+2)/(4k-5) <= (j+2)/(4j+7) < 1/2・
k >= j+3）なので sin は (0, (j+2)*th] で狭義増加、g は (0, pi/4) で
狭義増加（g' = -f = cos - sin > 0）、g は (-pi/4, 0] で < 1
（g' > 0 そこでも成立・g(0) = 1）、g <= sqrt(2)（全域）。

**場合 c >= 3**（このとき j >= 2）:
gamma = x' - c*th in ((2-c)*th, (2.5-c)*th) ⊂ (-(c-2)*th, -(c-2.5)*th)。
gamma > (2-c)*th >= (2-(j+1))*th = -(j-1)*th > -pi/4
（(j-1)*th <= (j-1)/(4j+7)*pi < pi/4 ⟺ 4(j-1) < 4j+7 ✓）かつ
gamma < (2.5-c)*th <= -0.5*th < 0。よって g(gamma) < 1。
beta = (j+2)*th - x' = (j+2)*th - 2*th - delta = j*th - delta。
j*th <= j*pi/(4j+7) < pi/4 ✓ かつ beta > j*th - th/2 > 0（j >= 2・
delta < th/2）。よって beta in (0, pi/4) で g(beta) > 1。
sin(c*th) < sin((j+2)*th)（c <= j+1 < j+2・sin 狭義増加）なので

    sin(c*th)*g(gamma) < sin((j+2)*th)*1 < sin((j+2)*th)*g(beta) ⟹ h^+ < 0。

**場合 c = 2**（j >= 1）: gamma = x' - 2*th = delta in (0, v/2) ⊂ (0, pi/4)、
beta = j*th - delta in (0, pi/4)（j*th < pi/4 同上・beta > 0 は j >= 1）。
gamma - beta = 2*delta - j*th < 0（2*delta < th <= j*th）なので
gamma < beta ⟹ g(gamma) < g(beta)。sin(2*th) < sin((j+2)*th) で
h^+ < 0。

**場合 c = 1, j >= 2**: gamma = x' - th = th + delta in (0, pi/4)
（1.5*th <= 1.5*pi/(4j+7) <= 1.5*pi/15 < pi/4・delta < th/2）、
beta = (j+1)*th - delta in (0, pi/4)。
gamma - beta = 2*delta + (1-j)*th <= 2*delta - th < 0 ⟹ gamma < beta ⟹
g(gamma) < g(beta)。sin(th) < sin((j+2)*th) で h^+ < 0。

**場合 c = 1, j = 1**（k >= 4・th < pi/11）: gamma = th + delta、
beta = 3*th - x' = th - delta ∈ (0, pi/4) で g(beta) > 1。
gamma = th + delta <= 1.5*th < 1.5*pi/11 < pi/4 で g(gamma) <= sqrt(2)。
sin(3*th) = sin(th)*(3 - 4*sin^2(th)) で
th < pi/11 < 2/7 ⟹ sin(th) < th < 2/7 ⟹
3 - 4*sin^2(th) > 3 - 16/49 = 131/49 > sqrt(2)
（(131/49)^2 = 17161/2401 > 2 ✓ 有理数認証）。
よって sin(3*th)*g(beta) > sin(3*th) > sin(th)*sqrt(2) >= sin(th)*g(gamma)
⟹ h^+ < 0。

**場合 c = 1, j = 0**（band は c = 1 のみ・r = k-1）:
gamma = th + delta、beta = 2*th - x' = -delta < 0。
g(beta) = g(-delta) = cos(delta) - sin(delta)。
h^+/2 = sin(th)*g(th+delta) - sin(2*th)*g(-delta) < 0 を変形すると
（sin(th) > 0 で割り、g(th+delta) = cos(th)(cos d + sin d) + sin(th)(cos d - sin d)
（d = delta）を展開）:

    h^+ < 0 <=> tan(delta) < R(th) := (cos th - sin th)/(3*cos th - sin th)

R'(th) = -2/(3*cos th - sin th)^2 < 0（分子分母の微分による直接計算:
n'd - nd' = (-sin - cos)(3cos - sin) - (cos - sin)(-3sin - cos) = -2）
なので R は狭義減少。k >= 4 のとき th < th_hi = pi/11 < 2/7 より

    tan(th) < tan(2/7) < (2/7)/(1 - (2/7)^2/3) = 42/143 < 14/47 < 1/3
    ⟹ R(th) > R(pi/11) >= 1/4   [R > 1/4 <=> tan(th) < 1/3]

（14/47 < 1/3 ⟺ 42 < 47 ✓・R(th) > 1/4 ⟺ 4(cos - sin) > 3cos - sin
⟺ cos > 3sin ⟺ tan < 1/3 ✓）。一方
delta < v/2 = pi/(2(4k-5)) <= pi/22 < 1/7 より

    tan(delta) < tan(1/7) < (1/7)/(1 - (1/7)^2/3) = 21/146 < 14/97 < 1/4
    （14/97 < 1/4 ⟺ 56 < 97 ✓・21/146 < 14/97 ⟺ 2037 < 2044 ✓）

よって tan(delta) < 1/4 < R(th) ⟹ h^+ < 0（k >= 4）。
pi < 22/7・pi/22 < 1/7・pi/11 < 2/7 は 333/106 < pi から認証。

**例外 (j,k,c) = (0,3,1)**: k = 3 では th_hi = pi/7 > pi/11 で上の
定数評価が壊れる。実際 h_lo = g(0) + f(0) - [f(6*th_lo) + g(6*th_lo)]
(th_lo = pi/8) = 1 - sqrt(2) < 0（sqrt(2) > 1414/1000・
(1414/1000)^2 = 1.999394 < 2 ✓ 有理数認証）かつ
h_hi = f(2*pi/7) + f(3*pi/7) - 2*sin(pi/7) ∈ (0.0429, 0.0431) > 0
（BigInt 有理数区間認証・sin/cos の交代級数の剰余評価）。
IVT よズ開窓内に根 ⟹ 条件付き。band で唯一の条件付き member ∎

**端点の符号**（E+ の糸�i�(�9b�y�8�j�/o��*8���[�H
�H8�i�aj9�y�':*/;�"N�����H�̻�"�HK���L�{�"x�i��[�Y[X�\�8�k�����y`)8�kRT��Ԉ9�d��byo#��"̍�L;�"x�j��8࢈��H�
�LJJ��H
����
��JJ��HB��[�
��JJ��HH������x� ��"��{�"]�HK�8�k��j8�cB�HH�[�
��J]�HH���
��J]�{�"�[�
�����H{�"x�j��
�LJ]�HH�
��J]�{�"�LHH�����8�k�
K�H8�i�h��b�;�"x�8ࢂ���H�����
��JJ��HH������H;�"���9��y�y�&�l$x�����J]����"x� ���H8�i��k��d��k�."��c8�c8�hx���a��jH8�j�` 9c%��fx���"���J]�H��"x�g��x� B�b�x�a:*ey/�x�i��k��cy����b8�Έ�HH8�k��j8�cH��HHH�[��H������"
�[��
�����W��HH
��[���H�x����[�
K̊{�"x� ����J]��K�8�k��j8�cx�k��
�LJ]�HH�\�
�H8�j������H�H�\�
�B��"��H8��H�HKͻ�"x�8࢈���\�
�HH�\�
�H8� ���H8�k�e����a�H8�k��mzfd8�j8�e��i��HH8� �����9���J���ՑQ8���aj9��B��\
�9���i�aj9�"yb�x��x�����8��;�"��OH�{�"x�j��i8�a8�i���9a�z`�9�.ykf9g*O����x� ���*/9�#�� ��"yb�x��x�����8��8�k��H�H�8�k��K����L_Hڊ̟x� ����H���8���H�H�H�H�\�P{�"̍�L:(�:hcJ������y�ycf:*��h��b�;�"x� ��HH�H��HH�[�;�"9�+9k���!��"x� ��d��k���i8�i�aj9�"yb�H�8ऺ(��)����"�\�P�8�k��\�PKؘ[�8�j:a�x�j�ࢹo�����h8�dx�i�(��)���j��k�.#z)�{�"x� ���\�PN�9cf:*��h��b�
�U�8�i�d#9`);�"̍�L9���KH8�j9d#9. 8�k��(c:+l:*��"x� ���[�:gg�/��i%��ۈ�[��[���8��H9a�z`�9�.x�j��e�����HH8��B�c��/��࠹`ox� ��[�9/��i%�
�JN����H8��HU�8�i�a�z`�9�.x�`�ࢸ��¹c��/��࠹�'�� �aj8�x��8�x�i�d#9`)8�#����d��8�i�̍�H:/�z(�8�i��k�Y�K\�Yۈ:)���+;�"��M����M��"x�k�.(y���j8ࠂ�aj9��9k���!��j��j��h��g��"\8�$�9`m8�k�̍�L9���Kx���\
�9`m8�k��+9����"x� ���[��\�
�L����HL�9aj��9�H���\��[��������y�)�c��i"yc%�/�8�o�B��i�M�
�M�Y[X�\����.#y. :!�8�������x����8�8����HK��KM�� �����9����P��T�P���H��ՑQ8���aj9��B����HH
J{�"�LHY[X�\���ї�8�k�[��\��"x�k�.(y���i��n��e��i��hy.��.�8�cx�j¸�j��x�j��a8� ��H�8�i��k���H�H�H8�i���x�����8��:fi9i%�� ���H���H
��\H9`m
�����H��K̊HH�]K̊H;�"�8�k�
K̊H8�i���y�yh��b��8���HHK��L�x����K̈]K̈K̻�"x� Z�H8�hH;�"9aly�"yh���c9�d��byo#΂��HHK��M
HH�̸�����\�Y
JHH�����
�܊]�HH������HB������H�����H;�"x� �̍�L:(�:hcK{�"9��y�ycf:*��h��b�;�"x�8ࢺe����a�B�8��H9a�z`�9�.x�j��e�� ��H
��\
�9`m
�����8�hH;�"9d#9. 8�k�aly�"yh���c:*ey/�y�H��H�̈8�iY[X�\�H��H
��
�L�J��HH������"
�L�]�HK̈H�8ह/o��*;�"x����H���[�ʝ�HH������"��HK̈
��8ह/o��*;�"{�"x� ��HHH�H8�i��\�PH8��H:(�:hcJ�8�i���y�ycf:*��h��b�8��H:e����a�H�8��H9a�z`�9�.x�j��e�� ����g����\H��X^HLˎL�KM8����_H�YKLM�8�hH8��\
���H�KLM�8�hH8���e�yoh�o#������H�����9�i�d"8��ºe����a�yaj:-l9���
�M���M�9�JH8�i�\HX^HLK��YKMH8��\
�Z[�H��KM��;�"�M���8�i�����z*�z*/;�"x� �����` 9c%��k�. 9�#��)ʊ��9aly�"yh���c9`)�����
�܊J��HH������HH8��܊]�H��"�
��H{�"x�o��g��k�
�܊]�H�HH��"�
��H�Hx��¹.#yc�� �N��
��H
�L�H
�
�LJHH��H�H{�"x� ��8�h��i����HH
JH8�c9e+�. 8�k�` 9c%���x�����8��8� �����n,9�d
���̍�H:/�z(�8�iK�̍�L�[X\��8�k��#�L�X��\��#x�k�.(y���j8ࠂ�h���c9��z)�ਸ��8������x�x����9讹k��� ��X��\�8�k�k�9aj8��x����8���H8�#8�jx�k��8�i�ࠂ��hy.��.�8�cx�j��j��x�j��a8�#{�"̍�H9�*�)���n����x��8�k��L�X��\�9�nyo�9c%�ं�����x��8஻�"x� �\H9`m8�k�h���c9`)8�c3��H9`m8���\
�9`m8�k�3���9`m8�i�� B��LHY[X�\�8�k�aly�"yh���c8स�k��ex���i�!!�ऺ`&����"9�)�c���k�\H8�i�,�8���\
�8�i��h��"x� �����8�8��8�x����������⭹�b�HP��T8��АS�S�Q����J���ѓP��T�P���H8�k�aj9���ՑQ;�"9b'y�by.#y�byo#��k��o�� ��9�g���9�':*/8�k��l9`)8�k�(�9b�y论*�x�i�� z*/9�#��k��+9/d��k��+8��x�x�8����k��b�*/9�#��"x� ��H9/��i%�
�JH8�k�����x�k��Y�[�9�"y�!��l:*�z*/;�"�H8�k�.�9.���&��l8�k�bl9/fz*ey/�x����8�k�HH�\�
�H8��iȞyni[K��yX��Ȟ8 ��6V�7W>8;��&vRֲ7�B6�V6������b�8�iȞ�����z�r�4��UDTE�8 ��9sz��y�BT���t�K��ZH�8;�fW&F�7G2K��kh��+�8;�6�V6����'V��B��iʮZ��ikТ�ȇ&W�6�V6��WB8�8~8;�hZ>K辙h�zK��Ȟ8 