#!/usr/bin/env python3
# Third wall for the e15 publication: the PROOF.md D-form (Unicode d-notation)
# is generated from the published e15fifteenth.py E15 expression, then
# MECHANICALLY INVERTED (Unicode parsed back to ASCII) and compared with the
# source expression TOKEN BY TOKEN.  Exact token-sequence equality proves the
# published D-form is a faithful rendering of the machine-generated equation
# (no transcription drift in either direction).
import re

src = open('/home/user/work/e10kit/e15fifteenth.py').read()
m = re.search(r'\n(E15 = \(Hc0 \* D13.*?)\nD14 = -E15', src, re.S)
assert m, 'E15 expression not found'
expr = m.group(1)
assert expr.endswith('+ X0) / Gp'), expr[-40:]

# ---- const name <-> display maps ----
def const_disp(name):
    letter = name[0]
    r = (len(name) - 2) // 1  # not used; derive from 'c' count
    r = name.count('c')
    if name == 'X0':
        return 'X'
    if name == 'Gp':
        return "G'"
    pr = {1: '\u2032', 2: '\u2033', 3: '\u2034', 4: '\u2057'}
    if r in pr:
        return letter + pr[r]
    sup = {5: '\u2075', 6: '\u2076', 7: '\u2077'}
    return letter + '\u207d\u207d'.join('') + letter  # placeholder, fixed below

# build properly: letter + ('c'*r) + '0' -> display
def name_to_disp(name):
    if name == 'X0':
        return 'X'
    letter = name[0]
    r = name.count('c')
    pr = {1: '\u2032', 2: '\u2033', 3: '\u2034', 4: '\u2057'}
    if r <= 4:
        return letter + pr[r]
    sup = {5: '\u2075', 6: '\u2076', 7: '\u2077'}
    return letter + '\u207d' + sup[r] + '\u207e'

SUB = {'0': '\u2080', '1': '\u2081', '2': '\u2082', '3': '\u2083', '4': '\u2084',
       '5': '\u2085', '6': '\u2086', '7': '\u2087', '8': '\u2088', '9': '\u2089'}
SUP = {'2': '\u00b2', '3': '\u00b3', '4': '\u2074', '5': '\u2075',
       '6': '\u2076', '7': '\u2077'}

def sub(n):
    return ''.join(SUB[c] for c in str(n))
def sup(n):
    return ''.join(SUP[c] for c in str(n))

# ---- ASCII -> Unicode D-form ----
def dterm_unicode(dt):
    # dt like 'D1 ** 7 / 5040' | 'D1 ** 6 * D2 / 720' | 'D1 * D12' | 'D6 ** 2 / 2'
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
body = expr[len('E15 = ('):-len(') / Gp')]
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

dform = '0 = G\u2032d' + sub(14) + '\n'
dform += item_unicode(items[0]) + '\n'
for it in items[1:]:
    dform += '+' + item_unicode(it) + '\n'
dform = dform.rstrip('\n')

# ---- Unicode -> ASCII inversion (independent parse of the display) ----
DISP2PR = {'\u2032': 1, '\u2033': 2, '\u2034': 3, '\u2057': 4}
DISP2SUP = {'\u2075': 5, '\u2076': 6, '\u2077': 7}
RSUB = {v: k for k, v in SUB.items()}
RSUP = {v: k for k, v in SUP.items()}

def parse_const(tok):
    if tok == 'X':
        return 'X0'
    letter = tok[0]
    rest = tok[1:]
    if rest.startswith('\u207d'):
        r = DISP2SUP[rest[1]]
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
    # const = letter (+ primes) or X, then d-expr
    i = 0
    if line[0] == 'X' and (len(line) == 1 or line[1] == 'd'):
        cn = 'X0'
        i = 1
    else:
        j = 1
        while j < len(line) and line[j] in DISP2PR or \
              (j < len(line) and line[j] == '\u207d'):
            if line[j] == '\u207d':
                j += 3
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
assert lines[0] == '0 = G\u2032d' + sub(14)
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
print('DBG-DFORM15:', 'PASS' if match else 'FAIL')

open('/home/user/work/e10kit/dform-e15-final.txt', 'w').write(dform + '\n')
print('dform-e15-final.txt written,', len(lines), 'lines')
