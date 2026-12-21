"""Validation record for the GF(4) smoothness judge (K2904) and the linear-engine fix (K2905).

Writes output/gf4_validation.json:
  * Fermat x^3+y^3+z^3+w^3 is smooth over F_4;
  * 20 random F_2-coefficient forms: the F_2 judge (Buchberger, smooth_on_surface)
    agrees with the GF(4) judge 20/20 (base change preserves smoothness);
  * the disputed form (first draw of random.Random(1) over F_4) where the old
    linear engine said "unit" while Bruchberger said singular: after the fix
    F_2 linear and F_2 Buchberger agree (singular), GF(4) says smooth, and the
    unit-ideal certificate 1 = sum c (m Q) verifies on all four charts (deg 4).
"""
import json
import os
import random
import time

import census
import gf4_certificate
import gf4_smooth
import smooth_on_surface

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = {}
    fermat = {tuple(e): 1 for e in census.MONO if sorted(e) == [0, 0, 0, 3]}
    out['fermat_smooth_F4'] = gf4_smooth.is_smooth(fermat)

    rng = random.Random(11)
    agree = 0
    n = 0
    for _ in range(20):
        cs = [rng.randrange(2) for _ in census.MONO]
        if not any(cs):
            continue
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        a = smooth_on_surface.is_smooth_on_surface(f, 2)
        b = gf4_smooth.is_smooth(f)
        n += 1
        agree += int(a == b)
    out['f2_basechange_agree'] = agree
    out['f2_basechange_total'] = n

    rng = random.Random(1)
    cs = [rng.randrange(4) for _ in census.MONO]
    disputed = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
    out['disputed_coefficients'] = cs
    out['disputed_f2_buchberger'] = smooth_on_surface.is_smooth_on_surface(
        disputed, 2, engine='buchberger')
    out['disputed_f2_linear'] = smooth_on_surface.is_smooth_on_surface(
        disputed, 2, engine='linear')
    out['disputed_gf4_smooth'] = gf4_smooth.is_smooth(disputed)

    charts = []
    t0 = time.time()
    for qs in gf4_smooth.chart_systems(disputed):
        for deg in range(2, 9):
            combo, rows = gf4_certificate.certificate(qs, deg)
            if combo is not None:
                ok, _ = gf4_certificate.check_certificate(qs, rows, combo, deg)
                charts.append({'deg': deg, 'verified': ok, 'rows': len(rows)})
                break
        else:
            charts.append({'deg': None, 'verified': False, 'rows': 0})
    out['disputed_certificates'] = charts
    out['certificate_seconds'] = round(time.time() - t0, 1)

    with open(os.path.join(HERE, 'output', 'gf4_validation.json'), 'w',
              encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in out.items() if k != 'disputed_coefficients'}))


if __name__ == '__main__':
    main()
