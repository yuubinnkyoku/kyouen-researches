"""W65: shared helpers (overlayfs-safe writes and Kissat stat parsing)."""
from __future__ import annotations

import gzip
import os
import re
import time
from pathlib import Path

CONF = re.compile(r"^c conflicts:\s+(\d+)", re.M)


def save_json(path: Path, value) -> None:
    raw = __import__("json").dumps(value, indent=1) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(20):
        tmp = path.with_suffix(path.suffix + ".tmp")
        try:
            with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(raw)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp, path)
            return
        except OSError:
            try:
                tmp.unlink()
            except OSError:
                pass
            time.sleep(0.5)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(raw)


def save_gz(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    try:
        with open(tmp, "wb") as stream, gzip.GzipFile(filename="", fileobj=stream,
                                                      mode="wb", mtime=0) as zipped:
            zipped.write(raw)
        os.replace(tmp, path)
    except OSError:
        try:
            tmp.unlink()
        except OSError:
            pass
        with open(path, "wb") as stream, gzip.GzipFile(filename="", fileobj=stream,
                                                       mode="wb", mtime=0) as zipped:
            zipped.write(raw)


def parse_conflicts(text: str) -> int | None:
    m = CONF.search(text)
    return int(m.group(1)) if m else None
