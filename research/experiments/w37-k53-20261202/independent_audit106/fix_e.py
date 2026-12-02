import re
s = open('part_e.py').read()
s = s.replace('res["K"] = {"sum": round(float(np.sum(evS[1:])), 6), "exp_-d": -d,\n                "sum2": round(float(np.sum(evS[1:] ** 2)), 6), "exp_2e-d2": 2 * e - d * d,\n                "sum3": round(float(np.sum(evS[1:] ** 3)), 6), "exp_6t-d3": 6 * tri - d ** 3}',
              'evn = evS[:-1]  # exclude the TOP eigenvalue d (regular graph)\n    res["K"] = {"sum": round(float(np.sum(evn)), 6), "exp_-d": -d,\n                "sum2": round(float(np.sum(evn ** 2)), 6), "exp_2e-d2": 2 * e - d * d,\n                "sum3": round(float(np.sum(evn ** 3)), 6), "exp_6t-d3": 6 * tri - d ** 3}')
s = s.replace('res["K"]["sum4"] = round(float(np.sum(evS[1:] ** 4)), 6)',
              'res["K"]["sum4"] = round(float(np.sum(evn ** 4)), 6)')
s = s.replace('res["H"]["K4_cliques"] = k4', 'res["H"]["K4_cliques"] = k4 // 4')
s = s.replace('"trA4_formula": N * d * d + 2 * sumc + 4 * C4',
              '"trA4_formula": N * d * d + 2 * sumc + 4 * (C4 // 2 + e * ((m - 2) * (m - 3) // 2))')
s = s.replace('res["K"]["C4"] = C4', 'res["K"]["C4"] = C4 // 2')
open('part_e.py', 'w').write(s)
print("patched")
