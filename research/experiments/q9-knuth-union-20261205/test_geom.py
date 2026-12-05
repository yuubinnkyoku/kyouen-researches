"""Sanity test of geom.py at q=3 (and the field tables)."""
import geom

for q in (3, 5, 9):
    F = geom.field(q)
    print(f"GF({q}) tables ok:",
          all(F.mul_t[a][F.inv_t[a]] == 1 for a in range(1, q)),
          "additive inverse:", all(F.add(a, F.neg(a)) == 0 for a in range(q)))

print("--- Singer data ---")
for q in (3, 5, 9):
    f, C, A, basis = geom.find_singer(q, verbose=True)
    F = geom.field(q)
    print(f"  q={q}: det(A)={geom.det(F, A)}, "
          f"order(C)={geom.mat_order_at_most(F, C, q*q+1)}")

print("--- W(3,3) ---")
q = 3
f, C, A, _ = geom.find_singer(q)
W = geom.build_W(q, A, verbose=True)
# closure checks
F = geom.field(q)
for i, s in enumerate(W["lines"]):
    for j, t in enumerate(W["lines"]):
        if i < j:
            if len(s & t) > 1:
                raise SystemExit("two lines meet in 2 points!")
print("  all lines pairwise meet in <= 1 point: ok")
print("  lines through a fixed point:", len(W["inc"][0]))
