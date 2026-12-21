"""Validate the whole corpus, then report only my own items' diagnostics.

common.validate takes the full list, so filter instead of running it on a
subset (a subset would report every relation target as missing).
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from tools.knowledge import common  # noqa: E402

MINE = ("K2520", "K2522", "K2523", "K2524", "K2525", "K2526")


def main():
    items, load_errors = common.load_items(ROOT)
    print("loaded", len(items), "items; loader errors", len(load_errors),
          "(pre-existing, other lanes)")
    res = common.validate(items)
    errs, warns = res[0], res[1] if len(res) > 1 else []
    pat = re.compile(r"^(" + "|".join(MINE) + r")\b")
    mine_err = [e for e in errs if pat.match(str(e))]
    mine_warn = [w for w in warns if pat.match(str(w))]
    print("total diagnostics:", len(errs), "errors,", len(warns), "warnings")
    print("mine:", len(mine_err), "errors,", len(mine_warn), "warnings")
    for e in mine_err:
        print("   ERR ", e)
    for w in mine_warn:
        print("   WARN", w)
    return 0 if not mine_err else 1


if __name__ == "__main__":
    sys.exit(main())
