"""Generate MANIFEST-sha256 for all kit files (relative paths)."""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {"make_manifest.py", "MANIFEST-sha256"}

def main():
    lines = []
    for root, dirs, files in os.walk(HERE):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, HERE)
            if (rel in SKIP or rel.startswith("solver/instance_") or
            "__pycache__" in rel or rel == "output/driver_stdout.log" or
            rel.startswith("K2") or rel.startswith("log-2026")):
                continue
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            lines.append(f"{h}  {rel}")
    out = os.path.join(HERE, "MANIFEST-sha256")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {out} ({len(lines)} files)")

if __name__ == "__main__":
    main()
