"""Exact minimum spanning tree weight, as fast as plain Python allows.

Reads the single graph in /input/<id>.in and writes the answer to
/output/<id>.out: the exact total weight of a minimum spanning tree,
or -1 when the graph is not connected.

Method: Kruskal's algorithm with three constant-factor choices that
matter at 100,000 edges.

* Parse with map(int, data.split()) so tokenising and integer
  conversion run in C, then take strided slices for the three
  columns instead of building per-edge tuples in Python.
* Sort edge indices by weight with sorted(..., key=ws.__getitem__).
  The sort compares the exact integer weights (up to 2**62 - 1, so
  no float ever touches them) and equal weights cost almost
  nothing, which suits graphs with many repeated weights.
* Union-find with union by size and path halving, inlined in the
  scan loop, stopping as soon as n - 1 edges are taken. Loops
  (u == v) are rejected by the same root check as any cycle edge,
  and a graph that runs out of edges before the tree is complete
  is disconnected, so the answer is -1. A single vertex needs no
  edges and answers 0.

The running total is a Python integer, so answers past 2**63 are
written in full.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    if nums[1] < n - 1:
        # Too few edges to join every vertex, loops or not.
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for i in order:
        u = us[i]
        v = vs[i]
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
