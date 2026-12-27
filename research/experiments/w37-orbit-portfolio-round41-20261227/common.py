"""Shared constants and exact-geometry helpers for round41 orbit portfolio.

Reads tracked inputs read-only. Writes nothing here.
"""
from __future__ import annotations

import contextlib
import datetime as _dt
import hashlib
import json
import os
import time
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
RUN = EXP / "run"
CLS = EXP / "classify"
BIN = EXP / "bin"

ROUND40 = ROOT / "research/experiments/w37-c4-sat-enum-round40-20261227"
ROUND39 = ROOT / "research/experiments/w37-c4-sym-round39-20261227"
ROUND38 = ROOT / "research/experiments/w37-c4-enum-round38-20261227"
ROUND37 = ROOT / "research/experiments/w37-c4-anchor-round37-20261227"
ROUND19 = ROOT / "research/experiments/w37-cegar-asym-round19-20261226"

META = json.loads((ROUND40 / "cnf_meta.json").read_text())
NV = int(META["nvars"])
NCL = int(META["nclauses"])
CAND = META["cand"]
LINES = META["lines"]
ANCHOR = META["anchor_lines"]
ANCHOR_BITS = sum(1 << L for L in ANCHOR)
Y0_HEX = META["y0_full_mask_hex"]
Y0_MASK = int(Y0_HEX, 16)
Y0_VARS = set(META["y0_vars"])
CNF_SHA = META["cnf_sha256"]
LINE_TO_VAR = {L: i + 1 for i, L in enumerate(CAND)}

H_PATH = ROUND39 / "Hcand_144x372.u16"
H = np.fromfile(H_PATH, dtype=np.uint16).reshape(144, 372)
H_ORDER = 144

CNF_PATH = ROUND40 / "residual.cnf"
H_SHA = hashlib.sha256(H_PATH.read_bytes()).hexdigest()

REGISTRY = EXP / "registry.tsv"
CLASSIFICATION = EXP / "classification.tsv"
ALERTS = CLS / "alerts.log"
LOCKFILE = EXP / "registry.lock"
KNOWN_ORBITS = EXP / "known_orbits.tsv"
KNOWN_MEMBERS = EXP / "known_members.tsv"

REGISTRY_HEADER = [
    "orbit_id", "key_hex", "raw_hex", "orbit_size", "stab_order",
    "worker", "wall_time", "elapsed_s", "solve_s", "classification",
]

CLASS_HEADER = [
    "orbit_id", "key_hex", "raw_hex", "direct_label", "direct_hit_step",
    "direct_max_steps", "spwalk_hit_step", "spwalk_max_steps",
    "spwalk_terminal_hex", "terminal_label", "status", "classifier_wall_s",
]


def now_iso() -> str:
    return _dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


def sha256_file(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_cnf():
    cl = []
    with open(CNF_PATH, "r", encoding="utf-8") as f:
        for line in f:
            if line[0] in "cp":
                continue
            cl.append([int(x) for x in line.split()[:-1]])
    return cl


def validate_sel(sel):
    """Full anchored geometry validation of one residual model.

    sel: 96 distinct 1-based residual variables. Returns the 400-line int mask.
    """
    assert len(sel) == 96 and len(set(sel)) == 96, ("count", len(sel), len(set(sel)))
    assert all(1 <= v <= NV for v in sel)
    loads = [0] * 400
    mask = ANCHOR_BITS
    for L in ANCHOR:
        for p in LINES[L]:
            loads[p] += 1
    for v in sel:
        L = CAND[v - 1]
        assert not ((mask >> L) & 1), "duplicate line"
        mask |= 1 << L
        for p in LINES[L]:
            loads[p] += 1
    assert all(x == 2 for x in loads), ("loads", sorted(set(loads)))
    assert mask.bit_count() == 100
    assert (mask & ANCHOR_BITS) == ANCHOR_BITS
    return mask


def mask_to_sel(mask):
    """Valid completion mask -> sorted 1-based residual vars (bit iteration)."""
    m = mask & ~ANCHOR_BITS
    sel = []
    while m:
        lsb = m & -m
        L = lsb.bit_length() - 1
        v = LINE_TO_VAR.get(L)
        if v is None:
            raise ValueError(f"non-candidate line {L} in mask")
        sel.append(v)
        m ^= lsb
    sel.sort()
    return sel


def mask_to_hex(mask) -> str:
    return f"{mask:0100x}"


def orbit_of(sel):
    """Distinct H-images of a 1-based residual selection, sorted tuples of 1-based vars."""
    base = np.array(sel, dtype=np.int64) - 1
    members = set()
    for r in range(H_ORDER):
        img = H[r, base].astype(np.int64) + 1
        members.add(tuple(sorted(int(x) for x in img)))
    return sorted(members)


def validated_orbit(raw_mask):
    """From a validated full mask compute all distinct H-members, validate each.

    Returns dict(key_hex, orbit_size, stab_order, raw_hex, members(list tuples),
    member_hexes, member_masks).
    """
    sel = mask_to_sel(raw_mask)
    check = validate_sel(sel)
    assert check == raw_mask, (hex(check), hex(raw_mask))
    members = orbit_of(sel)
    osize = len(members)
    assert H_ORDER % osize == 0
    member_hexes = []
    member_masks = []
    for mem in members:
        assert len(mem) == 96
        mm = validate_sel(list(mem))
        member_masks.append(mm)
        member_hexes.append(mask_to_hex(mm))
    key = min(member_hexes)
    return {
        "key_hex": key, "orbit_size": osize, "stab_order": H_ORDER // osize,
        "raw_hex": mask_to_hex(raw_mask), "members": members,
        "member_hexes": member_hexes, "member_masks": member_masks,
    }


@contextlib.contextmanager
def registry_lock(timeout=120.0, poll=0.003):
    """Tiny cross-process exclusive lock via O_CREAT|O_EXCL lockfile."""
    t0 = time.time()
    fd = None
    while True:
        try:
            fd = os.open(str(LOCKFILE), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, f"{os.getpid()} {time.time():.3f}\n".encode())
            os.close(fd)
            break
        except FileExistsError:
            if time.time() - t0 > timeout:
                raise TimeoutError(f"registry lock timeout after {timeout}s")
            time.sleep(poll)
    try:
        yield
    finally:
        try:
            os.unlink(str(LOCKFILE))
        except FileNotFoundError:
            pass


def read_registry():
    """Return list of dict rows from registry.tsv. Caller may hold lock or tolerate atomic append."""
    path = REGISTRY
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        return []
    hdr = lines[0].split("\t")
    rows = []
    for ln in lines[1:]:
        if not ln.strip():
            continue
        parts = ln.split("\t")
        if len(parts) != len(hdr):
            continue
        rows.append(dict(zip(hdr, parts)))
    return rows


def read_registry_locked():
    with registry_lock():
        return read_registry()


def append_registry_row(fields):
    """Caller must hold registry_lock. fields ordered per REGISTRY_HEADER."""
    assert len(fields) == len(REGISTRY_HEADER), (len(fields), len(REGISTRY_HEADER))
    line = "\t".join(str(x) for x in fields) + "\n"
    with open(REGISTRY, "a", encoding="utf-8", newline="\n") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())


def read_classification():
    path = CLASSIFICATION
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        return []
    hdr = lines[0].split("\t")
    rows = []
    for ln in lines[1:]:
        if not ln.strip():
            continue
        p = ln.split("\t")
        if len(p) == len(hdr):
            rows.append(dict(zip(hdr, p)))
    return rows


def append_classification_row(fields):
    assert len(fields) == len(CLASS_HEADER), (len(fields), len(CLASS_HEADER))
    with open(CLASSIFICATION, "a", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(str(x) for x in fields) + "\n")
        f.flush()
        os.fsync(f.fileno())


def load_run_meta():
    return json.loads((RUN / "run_meta.json").read_text(encoding="utf-8"))
