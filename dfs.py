# dfs_iter.py
from puzzle import neighbors, GOAL

def dfs_iterative(start):
    stack = [start]
    visited = set([start])
    parent = {}
    nodes_generated = 1
    import time
    start_time = time.time()
    
    while stack:
        cur = stack.pop()
        if cur == GOAL:
            duration = time.time() - start_time
            path = []
            s = cur
            while s in parent:
                path.append(s)
                s = parent[s]
            path.append(s)
            path.reverse()
            return {"path": path, "nodes": nodes_generated, "time": duration}
        for n in neighbors(cur):
            if n not in visited:
                visited.add(n)
                parent[n] = cur
                stack.append(n)
                nodes_generated += 1
    return None
