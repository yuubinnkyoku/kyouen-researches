"""Script 01 -- geometry sanity checks and the positive control.

* rebuilds W(3,7) through the reused w37geom.build(7);
* checks the incidence numbers (400 points / 400 isotropic lines / 2450 polar lines,
  8 points per line, 8 isotropic lines per point, 400 hyperplanes with 57 points);
* replays the verified 2-ovoid witness: |S n L| must be 2 on all 400 isotropic lines
  (and 6 for the complement).  This calibrates the profile code used everywhere else.
"""

import w37alg as A


def main():
    A.banner("01  geometry + positive control")
    g = A.geom()

    per_point = [0] * g.n
    for L in g.iso:
        for p in L:
            per_point[p] += 1

    planes = g.build_planes()
    plane_sizes = sorted({len(P) for P in planes})
    pl_at = g.plane_through()

    checks = {
        "n_points": g.n,
        "n_iso_lines": len(g.iso),
        "n_polar_lines": len(g.polar),
        "n_lines_total": len(g.iso) + len(g.polar),
        "iso_line_sizes": sorted({len(L) for L in g.iso}),
        "iso_lines_per_point": sorted(set(per_point)),
        "n_hyperplanes": len(planes),
        "hyperplane_sizes": plane_sizes,
        "planes_per_point": sorted({len(x) for x in pl_at}),
        "chi_table": {str(v): int(A.CHI[v]) for v in range(A.Q)},
        "OK_400_400_2450": (
            g.n == 400
            and len(g.iso) == 400
            and len(g.polar) == 2450
            and sorted({len(L) for L in g.iso}) == [8]
            and sorted(set(per_point)) == [8]
            and len(planes) == 400
            and plane_sizes == [57]
        ),
    }

    pc = A.positive_control(g)
    checks["positive_control"] = pc

    print(f"points {g.n}, isotropic lines {len(g.iso)}, polar lines {len(g.polar)}, "
          f"hyperplanes {len(planes)} (each {plane_sizes} points)")
    print(f"iso lines per point: {sorted(set(per_point))}")
    print("positive control (verified 2-ovoid, 100 points):")
    print(f"  iso profile   : {pc['iso_profile']}")
    print(f"  polar profile : {pc['polar_profile']}")
    print(f"  complement (300 points) iso profile: {pc['complement_iso_profile']}")
    print(f"  PASS = {pc['PASS_2_per_line_on_all_400']}")
    print(f"  geometry checks OK = {checks['OK_400_400_2450']}")

    p = A.dump("geometry_and_control.json", checks)
    print(f"wrote {p}")
    assert pc["PASS_2_per_line_on_all_400"] and checks["OK_400_400_2450"]


if __name__ == "__main__":
    main()
