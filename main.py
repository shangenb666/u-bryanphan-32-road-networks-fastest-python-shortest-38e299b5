"""Multi-source shortest paths on up to 32 directed road networks.

Reads the single case file in /input (or $MAKEFUN_INPUT_DIR) and writes
the matching .out file in /output (or $MAKEFUN_OUTPUT_DIR); with no
input file it reads stdin and writes stdout, for the public sample.

Input: T, then per map 'N M S', S hub indices, then M roads 'u v w'
(non-negative w). Output per map: reachable-node count and the sum of
shortest distances from the nearest hub, one line per map.

Speed: the whole input is split once and converted with map(int, ...),
adjacency is a list of (v, w) tuple lists, and Dijkstra runs on a
binary heap with all hot names bound locally. Distances live in a
plain list with -1 for unreached, so the final count and sum are one
C-level pass each (sum over a filtered view via a generator would be
slower than the explicit loop kept here).
"""

import os
import sys
from heapq import heappop, heappush


def solve(data):
    it = iter(map(int, data.split()))
    try:
        maps = next(it)
    except StopIteration:
        return ""
    out = []
    append = out.append
    for _ in range(maps):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = [next(it) for _ in range(s)]  # duplicate hubs seed once
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)
            adj[u].append((v, w))
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heappush(heap, (0, h))
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd, v))
        reachable = 0
        total = 0
        for d in dist:
            if d >= 0:
                reachable += 1
                total += d
        append(f"{reachable} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(solve(data))
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
