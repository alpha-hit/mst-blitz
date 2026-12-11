"""Minimum Spanning Tree Blitz: fastest exact solver.

Reads one graph from $MAKEFUN_INPUT_DIR/<id>.in (or /input/<id>.in) and
writes the exact MST total weight, or -1 when disconnected, to
$MAKEFUN_OUTPUT_DIR/<id>.out (or /output/<id>.out).

Method: Kruskal with an index sort. The input is parsed in one pass
(map(int, data.split())); edges are split into parallel u/v/w lists and
only their indices are sorted by weight (key=w.__getitem__), so the
sort compares plain weights instead of tuples or packed big ints, and
Timsort runs in near-linear time on the many equal weights this
contest's tests contain. Union-find is flat lists with iterative path
halving and union by size, all locals, no function calls in the hot
loop; the loop stops as soon as n-1 tree edges are taken. Exact Python
ints throughout: weights reach 2^62-1 and totals pass 2^63.
"""
import os


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The harness puts exactly one file in the input dir; sort so the
    # choice is deterministic even if the directory listing order varies.
    name = sorted(os.listdir(idir))[0]
    with open(os.path.join(idir, name), "rb") as f:
        data = f.read()
    a = list(map(int, data.split()))
    n, m = a[0], a[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        u = a[2::3]
        v = a[3::3]
        w = a[4::3]
        # Sort indices by weight only: comparing plain weights is cheaper
        # than comparing tuples or packed big ints, and Timsort runs in
        # near-linear time when many weights are equal (weights 1/2/3,
        # zero-weight spans, repeated tree edges).
        order = sorted(range(m), key=w.__getitem__)
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            uu = u[i]
            vv = v[i]
            if uu == vv:
                continue
            x = uu
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            y = vv
            while par[y] != y:
                par[y] = par[par[y]]
                y = par[y]
            if x != y:
                if sz[x] < sz[y]:
                    x, y = y, x
                par[y] = x
                sz[x] += sz[y]
                total += w[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(odir, exist_ok=True)
    with open(os.path.join(odir, os.path.splitext(name)[0] + ".out"), "wb") as f:
        f.write(str(ans).encode() + b"\n")


if __name__ == "__main__":
    main()
