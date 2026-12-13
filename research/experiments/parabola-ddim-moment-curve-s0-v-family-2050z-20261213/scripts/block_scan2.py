#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Block-sporadic model confirmation scan.

Model (from window_scan at m in {50..58, 64, 100}):
  Block B = [14m-8, 14m-4, 14m, 14m+4, 14m+8]
          = [H(2;2), J_1(2,1), H(3;1), K(1,1), H(4;0)]  (consecutive census values)
  Sporadic pool s(m) = 2*8*(m-7) = 16m-112, offset from B start = 2m-104.
  even m in [52,60]: s merges with B element (2m-104)/4.
  odd m in [51,59]: s inserts at position 47+(m-49)/2.
  m = 50: s inserts before B (position 47).  m >= 61: s exits (position >= 52).
Predictions to check: m=59 insert at 51; m=61,63,65,70,85,125 pure block at 47..51.
"""
import sys
sys.path.insert(0, ".")
from d2m_deep_census import census_states


def main():
    for m in [59, 61, 63, 65, 70, 85, 125]:
        _, valstates, _, _ = census_states(m, 20 * m)
        vals = sorted(v for v in valstates if v > 0)
        B = [14 * m - 8, 14 * m - 4, 14 * m, 14 * m + 4, 14 * m + 8]
        s = 16 * m - 112
        seg51 = vals[47:52]
        pure = seg51 == B
        spos = vals.index(s) if s in valstates else -1
        print(f"m={m}: pos47..51={seg51} pure={'YES' if pure else 'NO'} "
              f"s={s} s_pos={spos} B_at={'47..51' if pure else 'shifted'}")
    print("BLOCK SCAN DONE")


if __name__ == "__main__":
    main()
