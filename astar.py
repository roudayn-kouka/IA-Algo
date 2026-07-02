# astar.py
from puzzle import neighbors, manhattan, GOAL
import heapq

def astar(start, heuristic=manhattan):
    open_heap = []
    heapq.heappush(open_heap, (heuristic(start), 0, start))
    came_from = {}
    g_score = {start:0}
    closed = set()
    nodes_generated = 1
    start_time = __import__("time").time()
    while open_heap:
        f, g, cur = heapq.heappop(open_heap)
        if cur in closed:
            continue
        if cur == GOAL:
            duration = __import__("time").time() - start_time
            # reconstruct
            path = []
            s = cur
            while s in came_from:
                path.append(s)
                s = came_from[s]
            path.append(s)
            path.reverse()
            return {"path":path, "nodes": nodes_generated, "time":duration}
        closed.add(cur)
        for n in neighbors(cur):
            tentative_g = g_score[cur] + 1
            if n in closed and tentative_g >= g_score.get(n, 1e9):
                continue
            if tentative_g < g_score.get(n, 1e9) or n not in [x[2] for x in open_heap]:
                came_from[n] = cur
                g_score[n] = tentative_g
                heapq.heappush(open_heap, (tentative_g + heuristic(n), tentative_g, n))
                nodes_generated += 1
    return None
