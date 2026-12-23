"""Stage 4: the general even-q census table and the K3049 cross-check.

The census theorem (proved in notes.md, verified element-wise at
q <= 16 in stage3 and model-wise at q <= 128 in stages 1-2):

  For every even q and every m in {0..q+1}, the sigma-invariant
  m-ovoids and m-covers of W(3,q) number exactly C(q/2, floor(m/2)),
  and they are precisely the V-family
  ({P_0} optional) + (unions of complete point pairs / line F-pairs).

This stage writes the census table for q = 2,4,8,16,32,64,128,256 and
checks the q = 4, 8, 16 columns against the values published in K3049
(research/knowledge/items/K3049-even-q-singer-torus-spectrum.md).
"""
import json


def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


# K3049 published censuses (sigma-invariant solution counts per m,
# both sides), from the K3049 evidence section (3).
K3049_PUBLISHED = {
    4: [1, 1, 2, 2, 1, 1],
    8: [1, 1, 4, 4, 6, 6, 4, 4, 1, 1],
    16: [1, 1, 8, 8, 28, 28, 56, 56, 70, 70, 56, 56, 28, 28, 8, 8, 1, 1],
}


def main():
    out = {}
    all_ok = True
    for m in range(1, 9):
        q = 1 << m
        census = [C(q // 2, mm // 2) for mm in range(q + 2)]
        entry = {
            "q": q,
            "census_per_m": census,
            "total_sigma_invariant_per_side": sum(census),
        }
        if q in K3049_PUBLISHED:
            match = census == K3049_PUBLISHED[q]
            entry["k3049_published"] = K3049_PUBLISHED[q]
            entry["k3049_match"] = match
            all_ok = all_ok and match
        if q >= 32:
            entry["new_value_beyond_k3049"] = True
            entry["beyond_published_q_le_9"] = True
        out["q%d" % q] = entry
        line = "q=%3d: %s" % (q, census if q <= 16 else
                              str(census[:6]) + " ... C(%d, floor(m/2))" % (q // 2))
        print(line)
    with open("outputs/stage4-census-table.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote outputs/stage4-census-table.json")
    print("K3049 cross-check:", "PASS" if all_ok else "FAIL")
    assert all_ok


if __name__ == "__main__":
    main()
