"""Scan the two knowledge items for encoding defects (lone CR, tabs, trailing ws)."""
import sys

FILES = [
    r"research/knowledge/items/K1472-constant-intersection-spectrum.md",
    r"research/knowledge/items/K1473-w35-two-ovoid.md",
]

for f in FILES:
    b = open(f, "rb").read()
    print("==", f, "bytes", len(b))
    print("  CRLF", b.count(b"\r\n"), " LF", b.count(b"\n"), " CR", b.count(b"\r"),
          " loneCR", b.count(b"\r") - b.count(b"\r\n"))
    idx = 0
    while True:
        i = b.find(b"\r", idx)
        if i < 0:
            break
        if b[i + 1:i + 2] != b"\n":
            line = b[:i].count(b"\n") + 1
            print("  LONE-CR at line", line, repr(b[max(0, i - 45):i + 25].decode("utf8", "replace")))
        idx = i + 1
    print("  ends with newline:", b.endswith(b"\n"), repr(b[-16:]))
    # tabs / zero width chars
    txt = b.decode("utf8")
    for code, name in [(0x09, "TAB"), (0x200B, "ZWSP"), (0x00A0, "NBSP"), (0xFEFF, "BOM")]:
        n = txt.count(chr(code))
        if n:
            print("  contains", name, n)
    # trailing whitespace lines
    for ln, line in enumerate(txt.split("\n"), 1):
        if line != line.rstrip() and line.strip():
            print("  trailing-ws line", ln, repr(line[-12:]))
