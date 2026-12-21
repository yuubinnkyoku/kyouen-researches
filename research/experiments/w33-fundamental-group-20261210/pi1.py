"""Fundamental group of a 2-complex and a proof-producing Tietze simplifier.

`presentation` converts a finite 2-complex into the edge-path presentation of its
2-skeleton: generators are the edges outside a spanning tree, one relation per triangle.
`tietze` applies Tietze transformations until no generator can be eliminated.  Every step
is group-preserving, so a verdict of "trivial" is a proof; a stalled run proves nothing.

Words are tuples of nonzero ints, generator i being i+1 and its inverse -(i+1).
"""


def presentation(n_vertices, edges, triangles, tree=None):
    """Edge-path presentation of a 2-complex.

    edges: iterable of (u, v) with u < v.  triangles: iterable of (a, b, c) of pairwise
    distinct vertices.  tree: optional explicit spanning tree (set of (u, v)); otherwise
    a depth-first tree in stack order is computed.  The edge-path group does not depend
    on the tree, but the greedy eliminator's success can.
    """
    edges = [tuple(e) for e in edges]
    edge_set = set(edges)
    if tree is None:
        tree = _spanning_tree(n_vertices, edges)
    tree = set(tree)
    gens = sorted(edge_set - tree)
    index = {e: i for i, e in enumerate(gens)}
    rels = []
    for tri in triangles:
        a, b, c = tri
        word = []
        for u, v in ((a, b), (b, c), (c, a)):
            key = (u, v) if u < v else (v, u)
            if key in tree:
                continue
            g = index[key]
            word.append(g + 1 if u < v else -(g + 1))
        rels.append(cyclic_reduce(word))
    return len(gens), rels, tree


def _spanning_tree(n_vertices, edges):
    adj = {v: [] for v in range(n_vertices)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    tree = set()
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                tree.add((v, w) if v < w else (w, v))
                stack.append(w)
    if len(seen) != n_vertices:
        raise ValueError("2-complex is not connected")
    return tree


def reduce_word(word):
    out = []
    for g in word:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return out


def cyclic_reduce(word):
    word = reduce_word(list(word))
    while len(word) >= 2 and word[0] == -word[-1]:
        word = word[1:-1]
    return tuple(word)


def _substitute(word, g, replacement):
    """Replace every occurrence of g or -g in word by replacement or its inverse."""
    if g not in word and -g not in word:
        return word
    inv = tuple(-x for x in reversed(replacement))
    out = []
    for x in word:
        if x == g:
            out.extend(replacement)
        elif x == -g:
            out.extend(inv)
        else:
            out.append(x)
    return cyclic_reduce(out)


def _meta(word):
    """(set of gens appearing exactly once, set of all gens) of a cyclic word."""
    counts = {}
    for x in word:
        counts[abs(x)] = counts.get(abs(x), 0) + 1
    return {g for g, c in counts.items() if c == 1}, set(counts)


def tietze(n_gens, relations, max_len=4000, max_steps=200000, record=None):
    """Eliminate generators.  Returns (status, n_gens_left, n_rels_left, max_word_len).

    status is "trivial" only when every generator was eliminated through invertible
    Tietze steps, which certifies that the presented group is trivial.  The search is
    greedy and additionally bounded by `max_len` (longest intermediate word) and
    `max_steps`, so "stalled" is a statement about this run, never about the group: a
    stall can be lifted by raising the guards, and the guards are what produce it.
    """
    rels = {}
    once = {}
    present = {}
    nxt = 0
    for r in relations:
        w = cyclic_reduce(list(r))
        if not w:
            continue
        o, p = _meta(w)
        rels[nxt] = w
        once[nxt] = o
        present[nxt] = p
        nxt += 1
    live = set(range(1, n_gens + 1))
    longest = max((len(r) for r in rels.values()), default=0)
    steps = 0
    while steps < max_steps:
        choice = None
        for rid in sorted(rels):
            for g in once[rid]:
                if g in live:
                    choice = (rid, g)
                    break
            if choice:
                break
        if choice is None:
            break
        rid, g = choice
        r = rels[rid]
        if g in r:
            pos = r.index(g)
            head, tail = r[:pos], r[pos + 1:]
            # head * g * tail = 1  =>  g = head^-1 * tail^-1
            value = tuple(-x for x in reversed(head)) + tuple(-x for x in reversed(tail))
        else:
            pos = r.index(-g)
            # head * g^-1 * tail = 1  =>  g = tail * head
            value = r[pos + 1:] + r[:pos]
        value = cyclic_reduce(value)
        live.discard(g)
        if record is not None:
            record.append((g, list(value)))
        del rels[rid], once[rid], present[rid]
        touched = [j for j in rels if g in present[j]]
        for j in touched:
            s = _substitute(rels[j], g, value)
            del rels[j], once[j], present[j]
            if s:
                o, p = _meta(s)
                rels[j] = s
                once[j] = o
                present[j] = p
                longest = max(longest, len(s))
        if longest > max_len:
            return "stalled", len(live), len(rels), longest
        steps += 1
    if not live:
        if rels:
            raise AssertionError("nonempty relation with no generators left")
        return "trivial", 0, 0, longest
    return "stalled", len(live), len(rels), longest


def fundamental_group_status(vertices, edges, triangles, **kw):
    """Convenience: presentation + elimination, with the complex relabelled to 0..n-1."""
    labels = {v: i for i, v in enumerate(sorted(vertices))}
    ed = [(labels[u], labels[v]) for u, v in edges]
    tr = [(labels[a], labels[b], labels[c]) for a, b, c in triangles]
    n, rels, _tree = presentation(len(labels), ed, tr)
    return tietze(n, rels, **kw)


def skeleton_2(faces):
    """(vertices, edges, triangles) of a simplicial complex given as an iterable of faces."""
    verts, edges, tris = set(), set(), set()
    for f in faces:
        f = tuple(f)
        if len(f) == 1:
            verts.add(f[0])
        elif len(f) == 2:
            edges.add(f)
            verts.update(f)
        elif len(f) == 3:
            tris.add(f)
            verts.update(f)
        else:
            verts.update(f)
    # a cell of size > 3 contributes all of its edges, triangles and vertices
    for f in faces:
        f = tuple(sorted(f))
        for i in range(len(f)):
            for j in range(i + 1, len(f)):
                edges.add((f[i], f[j]))
                for k in range(j + 1, len(f)):
                    tris.add((f[i], f[j], f[k]))
    tris = {tuple(sorted(t)) for t in tris if len(set(t)) == 3}
    return verts, edges, tris


def tietze_certificate(n_gens, relations, **kw):
    """Run `tietze` and also return a hash of the elimination sequence.

    The sequence records (generator, value) only: it does not record which relation
    justified each step, so a third party can check that the steps are Tietze steps but
    must redo the search to confirm the choice.  The hash pins the run, not a
    self-contained proof.
    """
    import hashlib
    import json
    seq = []
    status, live, nrel, longest = tietze(n_gens, relations, record=seq, **kw)
    blob = json.dumps(seq, separators=(",", ":")).encode()
    return status, live, nrel, longest, hashlib.sha256(blob).hexdigest(), len(seq)
