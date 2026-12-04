"""Import the from-scratch W(3,q) geometry of the spread-resolution experiment.

The geometry is *not* reimplemented here: `../w37-spread-resolution-csp-20261204/
geom.py` builds W(3,q) from the definition and is itself self-tested.  Reusing it
keeps a single source of truth for point/line labelling.
"""

from __future__ import annotations

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_GEOM_DIR = os.path.join(os.path.dirname(_HERE), "w37-spread-resolution-csp-20261204")
if _GEOM_DIR not in sys.path:
    sys.path.insert(0, _GEOM_DIR)

import geom  # noqa: E402

Geometry = geom.Geometry
FORMS = geom.FORMS
mask_of = geom.mask_of

__all__ = ["geom", "Geometry", "FORMS", "mask_of"]
