"""Compare byte-line numbers, text-mode line numbers and the read-tool view."""
from pathlib import Path

ITEM = Path(r"research/knowledge/items/K1472-constant-intersection-spectrum.md")
raw = ITEM.read_bytes()
txt = ITEM.read_text(encoding="utf8")
raw_lines = raw.decode("utf8").split("\n")
txt_lines = txt.split("\n")
print("raw split:", len(raw_lines), " text mode split:", len(txt_lines))
for i in range(112, 142):
    r = raw_lines[i - 1] if i - 1 < len(raw_lines) else "<eof>"
    t = txt_lines[i - 1] if i - 1 < len(txt_lines) else "<eof>"
    flag = "" if r == t else "   <<<DIFF"
    print(f"{i:4d} RAW {r[:70]!r}{flag}")
    if r != t:
        print(f"     TXT {t[:70]!r}")
