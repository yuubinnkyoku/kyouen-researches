"""W(E6)-module structure of incidence kernels/cokernels for the 10 sets (K3144).

K3142/K3143 gave ranks/SNFs.  Here we combine the census character
decompositions pi_S (multiplicity-free for the line module) with the ranks to
identify the image, kernel and rational cokernel as W(E6)-modules.

pi_lines = 1+chi6(row3)+chi20(row11) (27).  Since it is multiplicity-free,
the image of B_S (a W-submodule of pi_lines) is uniquely determined by its
dimension:
  rank 21 -> image = 1+chi20(row11) (dims 1+20), cokernel = chi6(row3);
  rank 27 -> image = pi_lines, cokernel = 0.
The kernel is then pi_S - image (a nonnegative sum of irreps).

Results (over Q; integral torsion is in K3143):
  lines27       image 1+3+11,         kernel 0
  ds36          image 1+11,            kernel chi15(row8) (15), coker chi6(row3)
  tri45         image 1+11,            kernel chi24(row13) (24), coker chi6(row3)
  sixers72      image 1+3+11,          kernel chi15(row8)+chi30(row15) (45)
  int135        image 1+3+11,          kernel chi20(row11)+chi24(row13)+chi64(row20) (108)
  skew216       image 1+3+11,          kernel chi15(row8)+chi20(row11)+chi30(row15)
                                         +chi60(row17)+chi64(row20) (189)
  pairs351      image 1+3+11,          kernel 1+chi6(row3)+chi15(row8)+3chi20(row11)
                                         +chi24(row13)+chi30(row15)+chi60(row17)+2chi64(row20) (324)
  flags135      same as int135          kernel 108
  sixerline432  image 1+3+11,          kernel chi6(row3)+chi15(row6)+chi15(row8)+2chi20(row11)
                                         +2chi30(row15)+chi60(row17)+2chi64(row20)+chi81(row23) (405)
  dsline432     same as sixerline432    kernel 405

Writes output/incidence_kernel_modules.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    atlas = json.load(open(os.path.join(OUT, "incidence_atlas.json"),
                          encoding="utf-8"))
    schemes = cen["schemes"]
    dec = cen["character_decompositions"]
    res = atlas["results"]

    def dict_from(d):
        return {str(x["row"]): x["multiplicity"] for x in d}

    line = dict_from(dec["lines27"])
    out_sets = {}
    for S in schemes:
        pi = dict_from(dec[S])
        rank = res[S]["rank"]
        # find subset of line irreps giving rank
        image = {}
        if rank == 27:
            image = dict(line)
        elif rank == 21:
            image = {"1": 1, "11": 1}
        else:
            raise AssertionError((S, rank))
        ker = {}
        for k in set(pi) | set(image):
            v = pi.get(k, 0) - image.get(k, 0)
            assert v >= 0, (S, k, pi, image)
            if v:
                ker[k] = v
        coker = {}
        for k in set(line) | set(image):
            v = line.get(k, 0) - image.get(k, 0)
            assert v >= 0
            if v:
                coker[k] = v
        out_sets[S] = {
            "size": res[S]["size"],
            "pi": pi,
            "image": image,
            "kernel": ker,
            "coker_Q": coker,
            "torsion_invariant_factors": res[S]["torsion_invariant_factors"],
            "kernel_dim": sum(int(k) * v for k, v in ker.items()) if False else None,
        }
        # compute dimensions with degrees
        deg = {}
        for k in pi:
            pass
        out_sets[S]["kernel_dim"] = None

    # degrees from character table
    ct = json.load(open(os.path.join(OUT, "w_e6_character_table.json"),
                        encoding="utf-8"))
    deg = {str(i): ct["degrees"][i] for i in range(25)}
    checks = {"all_rank_kernel_dims": True}
    for S in schemes:
        r = out_sets[S]
        r["image_dim"] = sum(deg[k] * v for k, v in r["image"].items())
        r["kernel_dim"] = sum(deg[k] * v for k, v in r["kernel"].items())
        r["coker_dim"] = sum(deg[k] * v for k, v in r["coker_Q"].items())
        ok = (r["image_dim"] == res[S]["rank"]
              and r["kernel_dim"] == res[S]["kernel_dim"]
              and r["coker_dim"] == res[S]["left_kernel_dim"]
              and r["kernel_dim"] + res[S]["rank"] == res[S]["size"])
        checks["all_rank_kernel_dims"] &= ok
    # expected kernels
    checks["ds36_kernel_chi15_row8_coker_chi6_row3"] = (
        out_sets["ds36"]["kernel"] == {"8": 1}
        and out_sets["ds36"]["coker_Q"] == {"3": 1})
    checks["tri45_kernel_chi24_row13_coker_chi6_row3"] = (
        out_sets["tri45"]["kernel"] == {"13": 1}
        and out_sets["tri45"]["coker_Q"] == {"3": 1})
    checks["sixers72_kernel_row8_row15"] = (
        out_sets["sixers72"]["kernel"] == {"8": 1, "15": 1})
    checks["int135_ker_row11_row13_row20"] = (
        out_sets["int135"]["kernel"] == {"11": 1, "13": 1, "20": 1})
    checks["skew216_ker_row8_11_15_17_20"] = (
        out_sets["skew216"]["kernel"]
        == {"8": 1, "11": 1, "15": 1, "17": 1, "20": 1})
    checks["pairs351_ker_mult"] = (
        out_sets["pairs351"]["kernel"]
        == {"1": 1, "3": 1, "8": 1, "11": 3, "13": 1, "15": 1,
            "17": 1, "20": 2})
    checks["flags_same_as_int135"] = (
        out_sets["flags135"]["kernel"] == out_sets["int135"]["kernel"]
        and out_sets["flags135"]["image"] == out_sets["int135"]["image"])
    checks["sixerline_dsline_same_kernel"] = (
        out_sets["sixerline432"]["kernel"]
        == out_sets["dsline432"]["kernel"])
    out = {
        "title": "W(E6)-module structure of incidence kernels/cokernels",
        "image_cokernel_rule": "rank21 -> image 1+11, coker 3; rank27 -> image 1+3+11, coker 0",
        "sets": out_sets,
        "checks": checks,
    }
    with open(os.path.join(OUT, "incidence_kernel_modules.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for S in schemes:
        r = out_sets[S]
        print(S, "image", r["image"], "ker", r["kernel"], "coker",
              r["coker_Q"], "dims", r["image_dim"], r["kernel_dim"],
              r["coker_dim"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
