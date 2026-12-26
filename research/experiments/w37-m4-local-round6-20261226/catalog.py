"""Load known W(3,7) m=4 line-cover catalogs in wplane indexing (read-only).

All returned masks are Python ints with bit i = wplane isotropic line i.
Only scratch/m4-local-round6 is written (by callers).
"""
import gzip
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
INV = os.path.join(ROOT, "research", "experiments", "w37-invariant-m4-census-20261226", "output")
SYM = os.path.join(ROOT, "research", "experiments", "w37-symmetric-m4-covers-20261226", "output")
NONS = os.path.join(ROOT, "research", "experiments", "w37-nonsinger-m4-20261226", "output")


def load_geometry():
    g = json.load(open(os.path.join(HERE, "geometry.json")))
    return g["lines"], g["lines_through"]


def mask_loads(mask, lines):
    ld = [0] * 400
    m = mask
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        for p in lines[v]:
            ld[p] += 1
        m ^= lsb
    return ld


def verify_mask(mask, lines):
    return mask.bit_count() == 200 and all(x == 4 for x in mask_loads(mask, lines))


def tsv_masks(path):
    out = []
    with gzip.open(path, "rt") as f:
        header = f.readline().rstrip("\n").split("\t")
        mi = header.index("mask_hex")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) <= mi:
                continue
            try:
                m = int(parts[mi], 16)
            except ValueError:
                continue
            if m.bit_count() == 200:
                out.append(m)
    return out


def load_catalog(check=False):
    """Return dict group -> set of wplane masks (closed under complement where applicable)."""
    lines, _ = load_geometry()
    out = {}
    # tracked Singer 12 + 36 GSp transports (wplane indexing)
    ca = json.load(open(os.path.join(NONS, "cover_analysis.json")))
    km = set()
    for r in ca["records"]:
        m = 0
        for v in r["canonical_lines_sorted"]:
            m |= 1 << v
        km.add(m)
    out["known48_wplane"] = km
    # p5 exact complete (closed under complement)
    p5 = set(tsv_masks(os.path.join(INV, "p5_02_c_covers.tsv.gz")))
    assert len(p5) == 872
    out["p5_02_exact"] = p5
    # p3_00 partial raw + complements
    p300_raw = set(tsv_masks(os.path.join(INV, "p3_00_c_covers.tsv.gz")))
    full = (1 << 400) - 1
    out["p3_00_partial_raw"] = p300_raw
    out["p3_00_partial_closed"] = p300_raw | {full ^ m for m in p300_raw}
    p301_raw = set(tsv_masks(os.path.join(INV, "p3_01_c_covers.tsv.gz")))
    out["p3_01_partial_raw"] = p301_raw
    out["p3_01_partial_closed"] = p301_raw | {full ^ m for m in p301_raw}
    # B_pseudo / C_outer discovered closed sets
    b = set(tsv_masks(os.path.join(INV, "B_pseudo_milp_covers.tsv.gz")))
    out["B_pseudo_milp_closed"] = b
    c = set(tsv_masks(os.path.join(INV, "C_outer_milp_covers.tsv.gz")))
    out["C_outer_milp_closed"] = c
    # tracked invariant witnesses p5/p3/B/C (wplane indexing in symmetric output)
    tr = set()
    for name in ("B_pseudo_inv_m4.json", "C_outer_inv_m4.json", "p3_00_inv_m4.json", "p3_01_inv_m4.json", "p5_02_inv_m4.json"):
        p = os.path.join(SYM, name)
        if os.path.exists(p):
            d = json.load(open(p))
            m = 0
            for v in d["lines"]:
                m |= 1 << v
            if m.bit_count() == 200:
                tr.add(m)
    out["tracked_invariant"] = tr
    if check:
        bad = []
        for grp, ms in out.items():
            for m in ms:
                if not verify_mask(m, lines):
                    bad.append((grp, hex(m)))
        print("catalog verify bad:", len(bad), bad[:3])
    return out


def all_known_masks(cat=None):
    if cat is None:
        cat = load_catalog()
    full = (1 << 400) - 1
    allm = set()
    for grp, ms in cat.items():
        allm |= ms
        # exact-mask equality: a candidate equal to complement of known is also known-ish
        allm |= {full ^ m for m in ms}
    return allm


if __name__ == "__main__":
    cat = load_catalog(check=True)
    for k, v in cat.items():
        print(k, len(v))
    allm = all_known_masks(cat)
    print("union incl complements", len(allm))
