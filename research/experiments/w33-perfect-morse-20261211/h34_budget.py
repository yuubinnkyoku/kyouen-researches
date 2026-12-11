"""Probe: can M(H(3,4)) be certified perfect?  Headline if yes:

M(H(3,4)) ~ wedge of 1796 3-spheres, and its integral homology is
therefore Z in degree 3 with no torsion -- the one board round 78 skipped.
"""
import sys
import time

import perfect as P


def main():
    M = P.M
    name = sys.argv[1] if len(sys.argv) > 1 else "H34M"
    board = "H(3,4)"
    delta_levels, m_levels = M.board_complexes(board)
    levels = m_levels if name == "H34M" else delta_levels
    betti = (M.EXPECTED_M_BETTI[board] if name == "H34M"
             else M.EXPECTED_BETTI[board])
    t0 = time.time()
    print("faces", sum(len(l) for l in levels), "betti", betti, flush=True)
    adj = P.incidence(levels)
    print("incidence %.1fs" % (time.time() - t0), flush=True)
    report, low = M.certificate(levels, betti, augment_budget=0)
    print("default certificate", report["critical"], "%.1fs" % (time.time() - t0),
          flush=True)
    low2, log = P.cancel_all(levels, low, adj)
    print("cancellations", len(log), log[:12], "%.1fs" % (time.time() - t0),
          flush=True)
    final = M.verify_certificate(levels, list(low2.items()))
    print("final", final, "perfect", final["critical"] == list(betti),
          "%.1fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
