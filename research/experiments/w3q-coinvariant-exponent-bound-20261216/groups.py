"""Finite groups acting on free chain complexes.

A group is a multiplication table over an explicit element list.  Elements are
permutations of ``range(n_points)``, so generators are written down directly and the
group is closed under composition; ``n_points`` is only the carrier of the
permutations, never the group order (so the regular representation of small groups is
easy to write without committing to an abstract presentation).

A complex of *free* ZG-modules is a list of chain ranks ``r_k`` together with integer
coefficient vectors on the group, one per block of the differential.  The block for
``sum c_g g`` is the ``|G| x |G|`` matrix of left multiplication by that element; the
differential ``d_k: C_k -> C_{k-1}`` is the block matrix flattened.

The coinvariant complex ``C (x)_ZG Z`` replaces every block by its augmentation
``sum c_g``, which is the induced map on ``Z^(r_k)``.  ``C^G`` is *not* computed here:
for a free module the fixed lattice is ``Z*N`` in every summand and the correspondence
``N e_j |-> e_j`` is a chain isomorphism onto ``C_G``, so on free complexes the two
sides coincide.  The invariant side of the theorem is therefore tested on the corpus,
whose chain groups are *not* free; see ``bound.py`` gate D.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "w3q-coinvariant-integral-20261211"))

import integral as I  # noqa: E402


def compose(a, b):
    """``a`` after ``b``, for permutations given as image tuples."""
    return tuple(a[b[i]] for i in range(len(a)))


class Group:
    def __init__(self, name, elements):
        self.name = name
        self.elements = list(elements)
        self.index = {element: position for position, element in enumerate(self.elements)}
        self.order = len(self.elements)
        # table[g][h] = g*h, left multiplication by g maps basis h to basis g*h
        self.table = [[self.index[compose(g, h)] for h in self.elements]
                      for g in self.elements]

    def trivial(self):
        return [1] + [0] * (self.order - 1)

    def norm(self):
        return [1] * self.order

    def zero(self):
        return [0] * self.order


def generated(name, generators, n_points):
    identity = tuple(range(n_points))
    elements, index, frontier = [identity], {identity: 0}, [identity]
    while frontier:
        following = []
        for element in frontier:
            for generator in generators:
                product = compose(generator, element)
                if product not in index:
                    index[product] = len(elements)
                    elements.append(product)
                    following.append(product)
        frontier = following
    return Group(name, elements)


def cyclic(order):
    return generated("C%d" % order, [tuple((i + 1) % order for i in range(order))], order)


def klein():
    return generated("V4", [tuple([1, 0, 3, 2]), tuple([2, 3, 0, 1])], 4)


def symmetric3():
    return generated("S3", [tuple([1, 0, 2]), tuple([1, 2, 0])], 3)


def dihedral4():
    return generated("D4", [tuple([1, 2, 3, 0]), tuple([0, 3, 2, 1])], 4)


def quaternion():
    """Q8 in the regular representation: exponent 4, order 8.

    Both facts matter: the exponent bound of the item is ``|G|``, and this group is the
    cheapest witness that the bound cannot be replaced by the group exponent.
    """
    left_i = (1, 2, 3, 0, 5, 6, 7, 4)
    left_j = (4, 7, 6, 5, 2, 1, 0, 3)
    return generated("Q8", [left_i, left_j], 8)


def catalogue():
    return [cyclic(2), cyclic(3), cyclic(4), cyclic(5), klein(), cyclic(6),
            symmetric3(), dihedral4(), quaternion(), cyclic(9)]


def free_block(group, coefficients):
    """The ``|G| x |G|`` matrix of left multiplication by ``sum c_g g``."""
    order = group.order
    block = [[0] * order for _ in range(order)]
    for element in range(order):
        value = coefficients[element]
        if not value:
            continue
        image = group.table[element]
        for column in range(order):
            block[image[column]][column] += value
    return block


def flat(blocks):
    """Assemble a block matrix given as ``blocks[row][col]`` into one integer matrix."""
    height = len(blocks[0][0]) if blocks and blocks[0] and blocks[0][0] else 0
    width = len(blocks[0][0][0]) if blocks and blocks[0] and blocks[0][0] else 0
    rows, cols = len(blocks), len(blocks[0])
    out = [[0] * (cols * width) for _ in range(rows * height)]
    for block_row in range(rows):
        for block_col in range(cols):
            block = blocks[block_row][block_col]
            for row in range(height):
                for column in range(width):
                    out[block_row * height + row][block_col * width + column] = block[row][column]
    return out


def allocate(ranks, entries):
    """Consume ``entries`` row-major into the blocks of each differential."""
    diffs, position = [], 0
    for degree in range(1, len(ranks)):
        rows, cols = ranks[degree - 1], ranks[degree]
        blocks = [[entries[position + row * cols + column] for column in range(cols)]
                  for row in range(rows)]
        position += rows * cols
        diffs.append(blocks)
    return diffs


def free_complex(group, ranks, entries):
    """``(chain_ranks, differentials)`` of a complex of free ZG-modules.

    ``differentials[j]`` is the map with target ``C_j``, i.e. ``d_{j+1}``, which is the
    convention ``type_of`` uses.
    """
    blocks = allocate(ranks, entries)
    diffs = [flat([[free_block(group, element) for element in row] for row in stage])
             for stage in blocks]
    return [rank * group.order for rank in ranks], diffs


def coinvariant_complex(group, ranks, entries):
    """The complex ``C (x)_ZG Z``: every block becomes its augmentation."""
    blocks = allocate(ranks, entries)
    diffs = [[[sum(element) for element in row] for row in stage] for stage in blocks]
    return list(ranks), diffs


def check_complex(chain_ranks, diffs):
    """``d^2 = 0`` on the nose, as integer matrices."""
    for degree in range(len(diffs) - 1):
        product = I.matmul(diffs[degree], diffs[degree + 1])
        if any(product[row][column] for row in range(len(product))
               for column in range(len(product[0]))):
            return False
    return True
