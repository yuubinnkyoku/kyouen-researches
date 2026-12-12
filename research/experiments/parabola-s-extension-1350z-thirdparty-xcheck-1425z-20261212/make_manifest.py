"""Build MANIFEST-sha256 for the xcheck kit (all files except MANIFEST itself)."""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    entries = []
    for root, dirs, files in os.walk(HERE):
        dirs.sort()
        for f in sorted(files):
            if f == "MANIFEST-sha256":
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, HERE)
            entries.append((sha256(full), rel))
    entries.sort(key=lambda e: e[1])
    with open(os.path.join(HERE, "MANIFEST-sha256"), "w", encoding="utf-8", newline="\n") as fh:
        for h, rel in entries:
            fh.write(f"{h}  {rel}\n")
    print(f"wrote MANIFEST-sha256 with {len(entries)} entries")


if __name__ == "__main__":
    main()
