"""Exact minimum set cover for a batch of instances.

Method: subsets as Python-int bitmasks; empty, duplicate and dominated
subsets are dropped and elements are renumbered so that elements sharing
a subset with few others come first.  A packing lower bound (uncovered
elements pairwise sharing no subset each need their own subset) and the
size bound give a starting k, then a depth-first decision search tries
k, k+1, ... branching on the uncovered element with the fewest covering
subsets, with the same bounds pruning and a failed-state memo.
Deterministic: all tie-breaks are by fixed order.
"""

import os
import sys

BIT_INDEX = {1 << i: i for i in range(40)}


def solve_one(u, masks):
    full = (1 << u) - 1
    uniq = list({m for m in masks if m})
    union = 0
    for m in uniq:
        union |= m
    if union != full:
        return -1
    # Drop dominated subsets: one contained in another is never needed.
    uniq.sort(key=lambda m: -m.bit_count())
    sets = []
    for m in uniq:
        for kept in sets:
            if m & ~kept == 0:
                break
        else:
            sets.append(m)
    if sets[0] == full:
        return 1

    # Renumber elements by ascending compatibility (how many elements
    # share a subset with them); this makes the greedy packing bound,
    # which takes the lowest uncovered element first, much stronger.
    compat = [0] * u
    for m in sets:
        mm = m
        while mm:
            b = mm & -mm
            compat[BIT_INDEX[b]] |= m
            mm ^= b
    order = sorted(range(u), key=lambda e: compat[e].bit_count())
    pos = [0] * u
    for i, e in enumerate(order):
        pos[e] = i
    permuted = []
    for m in sets:
        nm = 0
        mm = m
        while mm:
            b = mm & -mm
            nm |= 1 << pos[BIT_INDEX[b]]
            mm ^= b
        permuted.append(nm)
    sets = sorted(permuted, key=lambda m: -m.bit_count())
    max_size = sets[0].bit_count()

    elem_sets = [[] for _ in range(u)]
    compat = [0] * u
    for m in sets:
        mm = m
        while mm:
            b = mm & -mm
            e = BIT_INDEX[b]
            elem_sets[e].append(m)
            compat[e] |= m
            mm ^= b
    incompat = [full & ~compat[e] for e in range(u)]
    deg = [len(x) for x in elem_sets]

    # Chunk tables: for each byte of the uncovered mask, the element in
    # that byte with the fewest covering subsets, packed as deg<<6|elem.
    mrv_tab = []
    for c in range(5):
        base = c * 8
        codes = [(deg[base + i] << 6) | (base + i) if base + i < u
                 else 999 << 6 for i in range(8)]
        tab = [999 << 6] * 256
        for v in range(1, 256):
            b = v & -v
            prev = tab[v ^ b]
            code = codes[BIT_INDEX[b]]
            tab[v] = code if code < prev else prev
        mrv_tab.append(tab)
    tab0, tab1, tab2, tab3, tab4 = mrv_tab

    # Root lower bound: packing + size.
    cand = full
    pack = 0
    while cand:
        pack += 1
        cand &= incompat[BIT_INDEX[cand & -cand]]
    lb = max(pack, -(-u // max_size))

    # One greedy cover as an upper bound; often it meets the bound.
    unc = full
    ub = 0
    while unc:
        best_m = 0
        best_gain = 0
        for m in sets:
            gain = (m & unc).bit_count()
            if gain > best_gain:
                best_gain = gain
                best_m = m
        unc &= ~best_m
        ub += 1
    if ub == lb:
        return ub

    sys.setrecursionlimit(10000)
    bit_index = BIT_INDEX

    def dfs(unc, rem, seen):
        if not unc:
            return True
        if rem == 0 or unc.bit_count() > rem * max_size:
            return False
        # Packing bound: build a clique of pairwise incompatible
        # uncovered elements; more than rem of them cannot be covered.
        cand = unc
        cnt = 0
        while cand:
            if cnt >= rem:
                return False
            cnt += 1
            cand &= incompat[bit_index[cand & -cand]]
        prev = seen.get(unc)
        if prev is not None and prev >= rem:
            return False
        seen[unc] = rem
        e = min(tab0[unc & 255], tab1[(unc >> 8) & 255],
                tab2[(unc >> 16) & 255], tab3[(unc >> 24) & 255],
                tab4[unc >> 32]) & 63
        for m in elem_sets[e]:
            if dfs(unc & ~m, rem - 1, seen):
                return True
        return False

    k = lb
    while k < ub:
        if dfs(full, k, {}):
            return k
        k += 1
    return ub


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out = []
    for _ in range(nums[0]):
        u = nums[pos]
        m = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(m):
            k = nums[pos]
            pos += 1
            mask = 0
            for j in range(pos, pos + k):
                mask |= 1 << nums[j]
            pos += k
            masks.append(mask)
        out.append(str(solve_one(u, masks)))
    return ("\n".join(out) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(input_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
