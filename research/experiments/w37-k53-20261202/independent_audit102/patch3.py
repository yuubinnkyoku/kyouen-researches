p = 'a1516.py'
s = open(p).read()
s = s.replace("    T = sum(comb(x, 2) for x in e)\n    rhs = ((q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K)",
              "    T = sum(x * (x - 1) // 2 for x in e)\n    rhs = ((q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K)")
s = s.replace("    T = sum(comb(x, 2) for x in e)\n    K = q * q + 1 + m",
              "    T = sum(x * (x - 1) // 2 for x in e)\n    K = q * q + 1 + m")
# m = 0 degree-histogram comparison: collapse expected the same way
s = s.replace("""         'deg_expected': {m * (q + 1): 1, m: q * (q + 1),
                         0: v - 1 - q * (q + 1)},""",
              """         'deg_expected': {m * (q + 1): 1, m: q * (q + 1),
                         0: v - 1 - q * (q + 1)},
         'deg_ok': deg == {k: c for k, c in
                           {m * (q + 1): 1, m: q * (q + 1),
                            0: v - 1 - q * (q + 1)}.items() if c},""")
s = s.replace("""                        and d['E_is_upper'] and d['j_values'] in ([0], [0, m])
                        and d['degree_hist'] == {k: v for k, v in d['deg_expected'].items() if v}
                        for d in ghost_res)""",
              """                        and d['E_is_upper'] and d['j_values'] in ([0], [0, m])
                        and d['deg_ok'] and d['deg_expected'] for d in ghost_res)""")
open(p, 'w').write(s)
print('patched', 'deg_ok' in s)
