#!/usr/bin/env python3
"""Minimum spanning tree total weight -- fastest exact solver.

Kruskal's algorithm over the edges sorted by weight, with an iterative
union-find (path halving + union by size). The input is read as bytes,
split and converted to integers in one C-level pass, and every edge is
packed into a single integer (weight << 32 | u << 16 | v) so the sort
compares plain integers instead of tuples. The rules cap the graph at
50,000 vertices, so 16 bits per endpoint is enough; a graph past
that bound (which the rules exclude) falls back to sorting plain
(w, u, v) tuples instead of packed integers.

Reads the graph from /input/<id>.in (the only file in /input) and
writes the MST total weight, or -1 when the graph is disconnected,
to /output/<id>.out. For local testing the input and output paths
may be given as arguments instead: python3 main.py in.in out.out

Python 3.13, standard library only. No network, no secrets.
Weights are exact integers (up to 2**62 - 1); the answer can pass
2**63 and is written in full.
"""

import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight of the graph in `data`, or -1."""
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    if n > 0xFFFF:
        return _solve_tuples(n, nums)
    packed = [(nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
              for i in range(2, len(nums), 3)]
    packed.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for p in packed:
        w = p >> 32
        u = (p >> 16) & 0xFFFF
        v = p & 0xFFFF
        if u == v:
            continue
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
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def _solve_tuples(n, nums):
    """Kruskal over (weight, u, v) tuples; same result, no packing."""
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, len(nums), 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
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
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        names = os.listdir(INPUT_DIR)
        in_name = names[0]
        stem = in_name[:-3] if in_name.endswith(".in") else os.path.splitext(in_name)[0]
        in_path = os.path.join(INPUT_DIR, in_name)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        out_path = os.path.join(OUTPUT_DIR, stem + ".out")
    with open(in_path, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open(out_path, "wb") as f:
        f.write(str(answer).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main(sys.argv)
