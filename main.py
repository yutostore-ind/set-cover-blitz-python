"""Exact minimum set cover for a batch of instances.

Reads the batch from /input/<id>.in (MAKEFUN_INPUT_DIR overrides the
directory) and writes one answer per instance to /output/<id>.out
(MAKEFUN_OUTPUT_DIR likewise): the fewest subsets whose union is the
whole universe, or -1 when some element is in no subset.

Subsets are integer bitmasks. Per instance: duplicates and subsets
contained in another subset are dropped, a greedy cover gives an
upper bound, and an iterative-deepening depth-first search tests
k = lower bound, lower bound + 1, ... Branching picks an uncovered
element that lies in few subsets and tries only the maximal covers
among the subsets containing it. Nodes are pruned by a packing bound
(elements pairwise sharing no subset each need their own subset), by
the largest cover any single subset can still make, and by a memo of
uncovered sets already proven uncoverable with k subsets.
"""

import os


def solve_instance(u, masks):
    full = (1 << u) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    uniq = list({m for m in masks if m})
    uniq.sort(key=int.bit_count, reverse=True)
    sets = []
    for m in uniq:
        for kept in sets:
            if m | kept == kept:
                break
        else:
            sets.append(m)
    if sets[0] == full:
        return 1

    elem_masks = [[] for _ in range(u)]
    conflict = [0] * u
    for m in sets:
        x = m
        while x:
            b = x & -x
            e = b.bit_length() - 1
            elem_masks[e].append(m)
            conflict[e] |= m
            x ^= b
    order = sorted(range(u), key=lambda e: len(elem_masks[e]))
    order_list = [(1 << e, elem_masks[e]) for e in order]
    maxsize = sets[0].bit_count()
    sets_ge = [None] * (maxsize + 2)
    for need in range(2, maxsize + 2):
        sets_ge[need] = [m for m in sets if m.bit_count() >= need]
    pack_list = [
        (1 << e, conflict[e])
        for e in sorted(range(u), key=lambda e: conflict[e].bit_count())
    ]

    # Greedy upper bound.
    uncovered = full
    ub = 0
    while uncovered:
        best = 0
        bestc = -1
        for m in sets:
            c = (m & uncovered).bit_count()
            if c > bestc:
                bestc = c
                best = m
        uncovered &= ~best
        ub += 1

    lb = -(-u // maxsize)
    if lb >= ub:
        return ub

    failed = {}
    failed_get = failed.get

    def dfs(uncovered, k):
        if not uncovered:
            return True
        if k == 0:
            return False
        bits = uncovered.bit_count()
        if bits > k * maxsize:
            return False
        # Packing bound.
        c = 0
        rem = uncovered
        for bit, conf in pack_list:
            if rem & bit:
                c += 1
                if c > k:
                    return False
                rem &= ~conf
                if not rem:
                    break
        # Some subset must still cover at least ceil(bits / k) new
        # elements, or k subsets cannot cover the rest.
        need = -(-bits // k)
        if need > 1:
            for m in sets_ge[need]:
                if (m & uncovered).bit_count() >= need:
                    break
            else:
                return False
        prev = failed_get(uncovered, -1)
        if prev >= k:
            return False
        for bit, cands in order_list:
            if uncovered & bit:
                break
        covs = []
        for m in cands:
            cov = m & uncovered
            for other in covs:
                if cov | other == other:
                    break
            else:
                covs.append(cov)
        if len(covs) > 1:
            covs.sort(key=int.bit_count, reverse=True)
        ok = False
        for cov in covs:
            if dfs(uncovered ^ cov, k - 1):
                ok = True
                break
        if not ok and k > prev:
            failed[uncovered] = k
        return ok

    for k in range(lb, ub):
        if dfs(full, k):
            return k
    return ub


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    answers = []
    if nums:
        pos = 1
        for _ in range(nums[0]):
            u = nums[pos]
            m = nums[pos + 1]
            pos += 2
            masks = []
            for _ in range(m):
                k = nums[pos]
                pos += 1
                mask = 0
                for _ in range(k):
                    e = nums[pos]
                    pos += 1
                    if 0 <= e < u:
                        mask |= 1 << e
                masks.append(mask)
            answers.append(solve_instance(u, masks))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(map(str, answers)) + "\n")


if __name__ == "__main__":
    main()
