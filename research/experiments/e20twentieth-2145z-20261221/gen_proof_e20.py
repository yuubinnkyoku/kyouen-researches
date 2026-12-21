#!/usr/bin/env python3
# PROOF.md assembler for the e20 kit: section 1 (per-letter group
# representation) is machine-cut from dform-e20-final.txt (no
# transcription), section 2 embeds the dform verbatim.  Mirrors
# gen_proof_e19.py (K2790).
import re

dform = open('/home/user/work/e20kit/dform-e20-final.txt').read().rstrip('\n')
lines = dform.split('\n')
assert lines[0] == '0 = G\u2032d\u2081\u2089'

# group dform lines by letter (two-letter EA handled first)
groups = {}
order = []
for l in lines[1:]:
    body = l.lstrip('+')
    if body.startswith('EA'):
        letter = 'EA'
    elif body.startswith('E'):
        letter = 'E'
    else:
        letter = body[0]
    if letter not in groups:
        groups[letter] = []
        order.append(letter)
    groups[letter].append(body)

LSEQ = ['G', 'H', 'K', 'L', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U',
        'V', 'W', 'X', 'Y', 'Z', 'J', 'E', 'EA']
assert order == LSEQ[1:], order

sec1 = []
sec1.append('- G (p=1): r \u2264 1 \u2192 G\u2032d\u2081\u2089\uff08\u672a\u77e5\u30fb\u65b9\u7a0b\u5f0f\u306e\u5de6\u8fba\uff09\n')
for letter in order:
    sec1.append('- ' + ' + '.join(groups[letter]) + '\n')

sec1_text = ''.join(sec1)
sec2_text = '\n```\n' + dform + '\n```\n'

open('/home/user/work/e20kit/proof-sections.txt', 'w').write(
    '=== SECTION 1 ===\n' + sec1_text + '\n=== SECTION 2 ===\n' + sec2_text)
print('section 1:', len(order), 'letters; section 2:', len(lines), 'dform lines')
