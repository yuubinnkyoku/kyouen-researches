"""Cross-check the direct fixed-line counts against K1734's orbit profiles.

`fixed_shapes.py` counts the fixed lines of a representative g directly, by
evaluating g on all 400 lines of the geometry.  K1734 recorded, independently,
the number k of orbits of g on the 400 lines with orbit sizes 1 and p.  Those
two descriptions are related by

    400 = f + p (k - f)        i.e.   f = (p k - 400) / (p - 1)

so the two computations must agree.  They come from different code paths (a
direct evaluation versus an orbit decomposition), so agreement is evidence that
neither has an indexing slip.

The fixed-line counts are the input to the fixed-line lemma of K1736, so this is
the check that the lemma is applied to the right numbers.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"


def main():
    decide = json.load(open(PREV / "decide_m3.json"))
    shapes = json.load(open(HERE / "output" / "fixed_shapes.json"))
    rows, ok_all = [], True
    for name, s in shapes.items():
        p = s["order"]
        k = decide[f"{name}/lines"]["ilp"]["k"]
        num = p * k - 400
        assert num % (p - 1) == 0, (name, p, k, num)
        derived = num // (p - 1)
        ok = derived == s["fixed_lines"]
        ok_all &= ok
        rows.append(dict(instance=name, order=p, line_orbits=k,
                         derived_fixed_lines=derived,
                         direct_fixed_lines=s["fixed_lines"], agree=ok))
        print(f"{name:9s} p={p} line_orbits={k:3d} derived={derived:3d} "
              f"direct={s['fixed_lines']:3d} {'ok' if ok else 'MISMATCH'}")
    assert ok_all
    # the lemma's input: does every fixed line have the required fixed points?
    print()
    for name, s in shapes.items():
        p = s["order"]
        per = sorted(set(s["fixed_points_per_fixed_line"]))
        if not s["fixed_lines"]:
            verdict = "vacuous (no fixed line)"
        elif p == 7:
            verdict = "excluded" if any(c < 8 for c in per) else "consistent"
        elif p == 3:
            verdict = "excluded" if any(c < 5 for c in per) else "consistent"
        else:
            verdict = "no constraint (p=5 allows 3 or 8)"
        print(f"{name:9s} p={p} fixed_points_per_fixed_line={per} -> {verdict}")
    json.dump(rows, open(HERE / "output" / "fixed_line_crosscheck.json", "w"),
              indent=1)
    print("\nall derived and direct fixed-line counts agree")


if __name__ == "__main__":
    main()
