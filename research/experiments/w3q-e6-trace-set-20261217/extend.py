"""Field embeddings between the finite fields of fields.py.

Why this module exists
----------------------
fields.py encodes an element of GF(p^m) as an integer label whose base-p digits are
the coordinates in the basis (1, alpha, ..., alpha^(m-1)) of GF(p)[alpha]/(f), where
f is the modulus polynomial that gf(p^m) chose.  Two such encodings for different m
are NOT compatible: the integer label 2 means "alpha" in GF(4) = F_2[alpha]/(a^2+a+1)
and "x" in GF(16) = F_2[x]/(x^4+x+1), and x is not in the GF(4) subfield of that
GF(16).  So evaluating the *same integer coefficient list* in GF(16) does not
compute the base change of a surface defined over GF(4); it computes a different
surface, in general with a different number of points.

Base change must go through an explicit embedding: find a root beta of the small
field's modulus polynomial inside the big field, and send alpha |-> beta.
"""


def _poly_eval_at(F, coeffs, x):
    """Evaluate sum coeffs[i] * x^i in the field F (Horner)."""
    acc = F.zero
    for c in reversed(coeffs):
        acc = F.add(F.mul(acc, x), int(c) % F.p)
    return acc


def embedding(source, target):
    """Map labels of the field `source` into the field `target` (an F_p-algebra map).

    Returns a list `m` with m[c] the label in `target` of the element labelled c in
    `source`, or raises if no embedding exists (e.g. the degrees do not divide).
    """
    if source.p != target.p:
        raise ValueError("different characteristics")
    if target.m % source.m != 0:
        raise ValueError("GF(p^%d) does not embed in GF(p^%d)" % (source.m, target.m))
    f = source.modulus
    if source.m == 1:
        return [c % target.p for c in range(source.q)]
    beta = None
    for cand in range(target.q):
        if _poly_eval_at(target, f, cand) == 0:
            beta = cand
            break
    if beta is None:
        raise ValueError("no root of the modulus polynomial found in the target field")
    out = []
    for c in range(source.q):
        digits = source._coeffs(c)
        acc = target.zero
        pw = target.one
        for d in digits:
            if d:
                acc = target.add(acc, target.mul(int(d) % target.p, pw))
            pw = target.mul(pw, beta)
        out.append(acc)
    return out


def embed_coeffs(source, target, coeffs):
    """Push a polynomial's coefficient dict through the embedding source -> target."""
    m = embedding(source, target)
    out = {}
    for e, c in coeffs.items():
        v = m[c]
        if v != target.zero:
            out[e] = v
    return out


def field_axioms_for_embedding(source, target):
    """Check that the label map is an injective ring map with the right image size."""
    m = embedding(source, target)
    ok_inj = len(set(m)) == source.q
    ok_zero = m[source.zero] == target.zero
    ok_one = m[source.one] == target.one
    ok_add = all(m[source.add(a, b)] == target.add(m[a], m[b])
                 for a in range(source.q) for b in range(source.q))
    ok_mul = all(m[source.mul(a, b)] == target.mul(m[a], m[b])
                 for a in range(source.q) for b in range(source.q))
    return {"injective": ok_inj, "zero": ok_zero, "one": ok_one,
            "additive": ok_add, "multiplicative": ok_mul}
