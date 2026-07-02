# bfs.py
from collections import deque
from puzzle import neighbors, GOAL

def bfs(start):
    visited = set([start])
    q = deque([start])
    parent = {}
    nodes_generated = 1
    start_time = __import__("time").time()
    while q:
        cur = q.popleft()
        if cur == GOAL:
            duration = __import__("time").time() - start_time
            path = []
            while cur in parent:
                path.append(cur)
                cur = parent[cur]
            path.append(cur)
            path.reverse()
            return {"path":path, "nodes": nodes_generated, "time":duration}
        for n in neighbors(cur):
            if n not in visited:
                visited.add(n)
                parent[n] = cur
                q.append(n)
                nodes_generated += 1
    return None
