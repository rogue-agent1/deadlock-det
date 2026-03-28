#!/usr/bin/env python3
"""deadlock_det - Deadlock detection using wait-for graph."""
import sys
def detect_deadlock(processes, held, waiting):
    graph={p:[] for p in processes}
    for p in processes:
        for r in waiting.get(p,[]):
            for q in processes:
                if r in held.get(q,[]) and q!=p: graph[p].append(q)
    visited=set(); rec_stack=set()
    def dfs(node, path):
        visited.add(node); rec_stack.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                cycle=dfs(neighbor, path+[neighbor])
                if cycle: return cycle
            elif neighbor in rec_stack:
                return path[path.index(neighbor):]
        rec_stack.discard(node); return None
    for p in processes:
        if p not in visited:
            cycle=dfs(p, [p])
            if cycle: return cycle
    return None
if __name__=="__main__":
    processes=["P1","P2","P3"]
    held={"P1":["R1"],"P2":["R2"],"P3":["R3"]}
    waiting={"P1":["R2"],"P2":["R3"],"P3":["R1"]}
    cycle=detect_deadlock(processes, held, waiting)
    if cycle: print(f"Deadlock detected: {' -> '.join(cycle)} -> {cycle[0]}")
    else: print("No deadlock")
    print("\nNo deadlock case:")
    waiting2={"P1":["R2"],"P2":["R3"],"P3":[]}
    cycle2=detect_deadlock(processes, held, waiting2)
    print(f"  {'Deadlock: '+' -> '.join(cycle2) if cycle2 else 'No deadlock'}")
