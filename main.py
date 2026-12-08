# 0/1 Knapsack Blitz — exact solver, fastest-CPU wins.
# Reads the single batch file in /input/<id>.in, writes answers to /output/<id>.out.
# Python 3.13 stdlib only. Per case it picks the cheapest exact method the case's
# bound allows: capacity DP, value DP, meet-in-the-middle, or the all-fit shortcut.
import os
from bisect import bisect_right
from itertools import accumulate

INF = 1 << 62  # larger than any achievable total weight (<= 20000 * 1e12)


def _dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a > b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(items, W, tot_v):
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a < b + w else b + w for a, b in zip(dp[v:], dp)]
    for ans in range(tot_v, -1, -1):
        if dp[ans] <= W:
            return ans
    return 0


def _mitm(items, W):
    n = len(items)
    h = n // 2
    left = [(0, 0)]
    for w, v in items[:h]:
        left += [(a + w, b + v) for a, b in left if a + w <= W]
    right = [(0, 0)]
    for w, v in items[h:]:
        right += [(a + w, b + v) for a, b in right if a + w <= W]
    right.sort()
    rw = [a for a, _ in right]
    rv = list(accumulate((b for _, b in right), max))
    best = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            t = v + rv[i]
            if t > best:
                best = t
    return best


def _pareto(items, W):
    # Safety net only (the bounds guarantee one of the methods above applies).
    # For one weight only the best value can survive: a pair with the same
    # weight and a lower value is dominated, so it is dropped here. Without
    # this the frontier grows with every equal-weight pair (it did not finish
    # in 30 s / ~900 MB on N=20000, W=60) instead of staying bounded by the
    # number of distinct weights.
    front = [(0, 0)]
    for w, v in items:
        cand = front + [(a + w, b + v) for a, b in front if a + w <= W]
        cand.sort()
        nf = []
        bv = -1
        for a, b in cand:
            if nf and a == nf[-1][0]:
                if b > nf[-1][1]:
                    nf[-1] = (a, b)
                    bv = b
            elif b > bv:
                nf.append((a, b))
                bv = b
        front = nf
    return front[-1][1]


def _solve_case(items, W, tot_w, tot_v):
    n = len(items)
    if n == 0:
        return 0
    if tot_w <= W:
        return tot_v
    c_w = n * W
    c_v = n * tot_v
    best_cost = None
    best_fn = None
    if c_w <= 2000000:
        best_cost, best_fn = c_w, 0
    if c_v <= 2000000 and (best_cost is None or c_v < best_cost):
        best_cost, best_fn = c_v, 1
    if n <= 30:
        c_m = ((1 << (n // 2 + 1)) + (1 << (n - n // 2 + 1))) * 2
        if best_cost is None or c_m < best_cost:
            best_cost, best_fn = c_m, 2
    if best_fn == 0:
        return _dp_capacity(items, W)
    if best_fn == 1:
        return _dp_value(items, W, tot_v)
    if best_fn == 2:
        return _mitm(items, W)
    return _pareto(items, W)


def solve(data):
    nums = map(int, data.split())
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = []
        tot_w = 0
        tot_v = 0
        for _ in range(n):
            w = next(it)
            v = next(it)
            if w <= W and v > 0:
                items.append((w, v))
                tot_w += w
                tot_v += v
        out.append(str(_solve_case(items, W, tot_w, tot_v)))
    return out


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
