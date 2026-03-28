#!/usr/bin/env python3
"""articulation_points - Find articulation points and bridges."""
import argparse, json
from collections import defaultdict

def find_ap_bridges(graph: dict):
    visited, disc, low, parent = set(), {}, {}, {}
    ap, bridges = set(), []
    timer = [0]
    def dfs(u):
        visited.add(u); disc[u] = low[u] = timer[0]; timer[0] += 1
        children = 0
        for v in graph.get(u, []):
            if v not in visited:
                children += 1; parent[v] = u; dfs(v)
                low[u] = min(low[u], low[v])
                if parent.get(u) is None and children > 1: ap.add(u)
                if parent.get(u) is not None and low[v] >= disc[u]: ap.add(u)
                if low[v] > disc[u]: bridges.append((u, v))
            elif v != parent.get(u):
                low[u] = min(low[u], disc[v])
    for v in graph:
        if v not in visited: parent[v] = None; dfs(v)
    return ap, bridges

def main():
    p = argparse.ArgumentParser(description="Articulation points & bridges")
    p.add_argument("file", help="JSON adjacency list (undirected)")
    args = p.parse_args()
    graph = json.loads(open(args.file).read())
    ap, bridges = find_ap_bridges(graph)
    print(f"Articulation points: {sorted(ap)}")
    print(f"Bridges: {bridges}")

if __name__ == "__main__":
    main()
