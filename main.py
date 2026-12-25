import os
import sys
sys.setrecursionlimit(10000)


def solve_one(universe, masks):
    full = (1 << universe) - 1
    union = 0
    uniq = set()
    for m in masks:
        if m:
            uniq.add(m)
            union |= m
    if union != full:
        return -1
    if full in uniq:
        return 1
    # Drop dominated subsets: a subset contained in another is never
    # strictly better than the larger one.
    ordered = sorted(uniq, key=int.bit_count, reverse=True)
    sets = []
    for m in ordered:
        for kept in sets:
            if m & ~kept == 0:
                break
        else:
            sets.append(m)
    sizes = [m.bit_count() for m in sets]

    # covering[e]: indices of subsets holding element e
    covering = [[] for _ in range(universe)]
    for i, m in enumerate(sets):
        mm = m
        while mm:
            low = mm & -mm
            covering[low.bit_length() - 1].append(i)
            mm ^= low
    freq = [len(c) for c in covering]
    # conflict[e]: elements sharing some subset with e (packing bound)
    conflict = [0] * universe
    for e in range(universe):
        c = 0
        for i in covering[e]:
            c |= sets[i]
        conflict[e] = c
    by_freq = sorted(range(universe), key=lambda e: freq[e])
    packing_pairs = [(1 << e, conflict[e]) for e in by_freq]

    def packing(rem):
        cnt = 0
        for bit, mask in packing_pairs:
            if rem & bit:
                cnt += 1
                rem &= ~mask
                if not rem:
                    break
        return cnt

    # Greedy upper bound.
    rem = full
    upper = 0
    while rem:
        best_gain = -1
        best_mask = 0
        for m in sets:
            gain = (m & rem).bit_count()
            if gain > best_gain:
                best_gain = gain
                best_mask = m
        rem &= ~best_mask
        upper += 1

    # Lower bounds: packing, size, and a dual-feasible weighting where
    # element e weighs 1 / (largest subset holding e), so every subset
    # carries total weight at most 1.
    lower = packing(full)
    biggest = sizes[0]
    size_bound = -(-universe // biggest)
    if size_bound > lower:
        lower = size_bound
    weight_sum = 0.0
    for e in range(universe):
        top = 0
        for i in covering[e]:
            if sizes[i] > top:
                top = sizes[i]
        weight_sum += 1.0 / top
    dual_bound = int(weight_sum + 0.999999)
    if dual_bound > lower:
        lower = dual_bound
    # Fewest largest subsets whose sizes add up to the universe.
    total = 0
    for idx, size in enumerate(sizes):
        total += size
        if total >= universe:
            if idx + 1 > lower:
                lower = idx + 1
            break
    if lower >= upper:
        return upper

    failed = {}

    def can(rem, k):
        if not rem:
            return True
        if k == 0:
            return False
        seen = failed.get(rem)
        if seen is not None and seen >= k:
            return False
        need = rem.bit_count()
        if need > k * biggest:
            failed[rem] = k
            return False
        if k == 1:
            for m in sets:
                if m & rem == rem:
                    return True
            failed[rem] = 1
            return False
        if packing(rem) > k:
            failed[rem] = k
            return False
        # Branch on the uncovered element with fewest covering subsets.
        branch = None
        branch_count = 10 ** 9
        mm = rem
        while mm:
            low = mm & -mm
            e = low.bit_length() - 1
            c = freq[e]
            if c < branch_count:
                branch_count = c
                branch = e
                if c == 1:
                    break
            mm ^= low
        cands = []
        for i in covering[branch]:
            gain_mask = sets[i] & rem
            cands.append((gain_mask.bit_count(), gain_mask))
        cands.sort(reverse=True)
        tried = []
        for _, gain_mask in cands:
            dominated = False
            for t in tried:
                if gain_mask & ~t == 0:
                    dominated = True
                    break
            if dominated:
                continue
            tried.append(gain_mask)
            if can(rem & ~gain_mask, k - 1):
                return True
        if seen is None or k > seen:
            failed[rem] = k
        return False

    for k in range(lower, upper):
        if can(full, k):
            return k
    return upper


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 0
    total = nums[pos]
    pos += 1
    answers = []
    for _ in range(total):
        universe = nums[pos]
        count = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(count):
            k = nums[pos]
            pos += 1
            mask = 0
            for j in range(pos, pos + k):
                mask |= 1 << nums[j]
            pos += k
            masks.append(mask)
        answers.append(str(solve_one(universe, masks)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
