#!/usr/bin/env python3
# Third wall for the e20 publication: the PROOF.md D-form (Unicode d-notation)
# is generated from the published e20twentieth.py E20 expression, then
# MECHANICALLY INVERTED (Unicode parsed back to ASCII) and compared with the
# source expression TOKEN BY TOKEN.  Exact token-sequence equality proves the
# published D-form is a faithful rendering of the machine-generated equation
# (no transcription drift in either direction).
# New for n=20: letter EA (position 20, two-char bare display), d-exponent
# up to 10 (d₁¹⁰, superscript pair ¹⁰), D-index up to 18, S⁽¹⁰⁾ highest
# derivative display (n=20 is the last order that gives S a new derivative).
import re

src = open('/home/user/work/e20kit/e20twentieth.py').read()
m = re.search(r'\n(E20 = \(Hc0 \* D18.*?)\nD19 = -E20', src, re.S)
assert m, 'E20 expression not found'
expr = m.group(1)
assert expr.endswith('+ EA0) / Gp'), expr[-40:]

# ---- const name <-> display maps ----
def name_to_disp(name):
    if name == 'EA0':
        return 'EA'
    if name == 'E0':
        return 'E'
    if name == 'J0':
        return 'J'
    if name == 'Gp':
        return "G'"
    letter = name[0]
    r = name.count('c')
    pr = {1: '\u2032', 2: '\u2033', 3: '\u2034', 4: '\u2057'}
    if r <= 4:
        return letter + pr[r]
    sup = {5: '\u2075', 6: '\u2076', 7: '\u2077', 8: '\u2078', 9: '\u2079',
           10: '\u00b9\u2070'}
    return letter + '\u207d' + sup[r] + '\u207e'

SUB = {'0': '\u2080', '1': '\u2081', '2': '\u2082', '3': '\u2083', '4': '\u2084',
       '5': '\u2085', '6': '\u2086', '7': '\u2087', '8': '\u2088', '9': '\u2089'}
SUP = {'0': '\u2070', '1': '\u00b9', '2': '\u00b2', '3': '\u00b3', '4': '\u2074',
       '5': '\u2075', '6': '\u2076', '7': '\u2077', '8': '\u2078', '9': '\u2079'}

def sub(n):
    return ''.join(SUB[c] for c in str(n))
def sup(n):
    return ''.join(SUP[c] for c in str(n))

# ---- ASCII -> Unicode D-form ----
def dterm_unicode(dt):
    # dt like 'D1 ** 10 / 3628800' | 'D1 ** 7 * D3 / 5040' | 'D1 * D13'
    parts = dt.split(' / ')
    den = parts[1] if len(parts) == 2 else None
    factors = parts[0].split(' * ')
    out = ''
    for f in factors:
        if ' ** ' in f:
            base, e = f.split(' ** ')
            out += 'd' + sub(base[1:]) + sup(e)
        else:
            out += 'd' + sub(f[1:])
    return out + ('/' + den if den else '')

def item_unicode(it):
    it = it.strip()
    if ' * ' not in it:
        return name_to_disp(it)
    cn, rest = it.split(' * ', 1)
    disp = name_to_disp(cn)
    rest = rest.strip()
    if rest.startswith('('):
        inner = rest[1:-1]
        terms = [t.strip() for t in inner.split(' + ')]
        return disp + '(' + '+'.join(dterm_unicode(t) for t in terms) + ')'
    return disp + dterm_unicode(rest)

# parse the source expression into items (split at top-level ' + ')
body = expr[len('E20 = ('):-len(') / Gp')]
items = []
depth = 0
cur = ''
for ch in body:
    if ch == '(':
        depth += 1
    elif ch == ')':
        depth -= 1
    if ch == '+' and depth == 0:
        items.append(cur)
        cur = ''
        continue
    cur += ch
items.append(cur)
items = [it.strip().lstrip('+').strip() for it in items]
items = [it for it in items if it]

dform = '0 = G\u2032d' + sub(19) + '\n'
dform += item_unicode(items[0]) + '\n'
for it in items[1:]:
    dform += '+' + item_unicode(it) + '\n'
dform = dform.rstrip('\n')

# ---- Unicode -> ASCII inversion (independent parse of the display) ----
DISP2PR = {'\u2032': 1, '\u2033': 2, '\u2034': 3, '\u2057': 4}
DISP2SUP = {'\u2075': '5', '\u2076': '6', '\u2077': '7', '\u2078': '8',
            '\u2079': '9', '\u00b9': '1', '\u2070': '0'}
RSUB = {v: k for k, v in SUB.items()}
RSUP = {v: k for k, v in SUP.items()}

def parse_const(tok):
    if tok == 'EA':
        return 'EA0'
    if tok == 'E':
        return 'E0'
    if tok == 'J':
        return 'J0'
    letter = tok[0]
    rest = tok[1:]
    if rest.startswith('\u207d'):
        r = int(''.join(DISP2SUP[c] for c in rest[1:-1]))
    else:
        r = sum(DISP2PR[c] for c in rest)
    return letter + 'c' * r + '0'

def read_sub(s, i):
    out = ''
    while i < len(s) and s[i] in RSUB:
        out += RSUB[s[i]]
        i += 1
    return out, i

def read_sup(s, i):
    out = ''
    while i < len(s) and s[i] in RSUP:
        out += RSUP[s[i]]
        i += 1
    return out, i

def dprod_ascii(s, i):
    """parse one product of d-factors starting at i; return (ascii, i)."""
    factors = []
    while i < len(s) and s[i] == 'd':
        i += 1
        subn_, i = read_sub(s, i)
        supn, i = read_sup(s, i)
        if supn:
            factors.append(f'D{subn_} ** {supn}')
        else:
            factors.append(f'D{subn_}')
    asc = ' * '.join(factors)
    if i < len(s) and s[i] == '/':
        i += 1
        den = ''
        while i < len(s) and s[i].isdigit():
            den += s[i]
            i += 1
        asc += ' / ' + den
    return asc, i

def invert_line(line):
    line = line.lstrip('+')
    # const = letter (+ primes) or bare EA/E/J, then d-expr
    i = 0
    if line.startswith('EA') and (len(line) == 2 or line[2] == 'd'):
        cn = 'EA0'
        i = 2
    elif line[0] in 'EJ' and (len(line) == 1 or line[1] == 'd'):
        cn = 'E0' if line[0] == 'E' else 'J0'
        i = 1
    else:
        j = 1
        while j < len(line) and line[j] in DISP2PR or \
              (j < len(line) and line[j] == '\u207d'):
            if line[j] == '\u207d':
                j = line.index('\u207e', j) + 1
            else:
                j += 1
        cn = parse_const(line[:j])
        i = j
    if i >= len(line):
        return cn
    if line[i] == '(':
        inner = line[i + 1:line.rindex(')')]
        prods = []
        k = 0
        while k < len(inner):
            if inner[k] == '+':
                k += 1
                continue
            p, k = dprod_ascii(inner, k)
            prods.append(p)
        return f'{cn} * (' + ' + '.join(prods) + ')'
    assert line[i] == 'd', (line, i)
    asc, i2 = dprod_ascii(line, i)
    assert i2 == len(line), (line, i2)
    return f'{cn} * {asc}'

lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d' + sub(19)
inverted_items = [invert_line(l) for l in lines[1:]]

# ---- token comparison ----
def tokenize(s):
    s = s.replace('(', ' ( ').replace(')', ' ) ')
    return s.split()

tok_src = tokenize(' '.join(items))
tok_inv = tokenize(' '.join(inverted_items))
n = len(tok_src)
match = tok_src == tok_inv
print(f'source tokens: {n}   inverted tokens: {len(tok_inv)}')
if match:
    print(f'TOKEN-SEQUENCE EXACT MATCH: {n} tokens')
else:
    for k in range(min(n, len(tok_inv))):
        if tok_src[k] != tok_inv[k]:
            print(f'first mismatch at {k}: {tok_src[k]!r} vs {tok_inv[k]!r}')
            break
print('DBG-DFORM20:', 'PASS' if match else 'FAIL')

open('/home/user/work/e20kit/dform-e20-final.txt', 'w').write(dform + '\n')
print('dform-e20-final.txt written,', len(lines), 'lines')
