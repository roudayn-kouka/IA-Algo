# puzzle.py
# 8-puzzle representation and helpers
from collections import deque
import heapq

GOAL = (1,2,3,4,5,6,7,8,0)  # 0 for empty

def neighbors(state):
    # state is a tuple of length 9
    idx = state.index(0)
    x, y = divmod(idx, 3)
    moves = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            nidx = nx*3 + ny
            lst = list(state)
            lst[idx], lst[nidx] = lst[nidx], lst[idx]
            moves.append(tuple(lst))
    return moves

def manhattan(state):
    dist = 0
    for i, v in enumerate(state):
        if v == 0: continue
        goal_pos = v-1
        gx, gy = divmod(goal_pos, 3)
        x, y = divmod(i, 3)
        dist += abs(gx-x) + abs(gy-y)
    return dist

def misplaced(state):
    return sum(1 for i,v in enumerate(state) if v!=0 and v!=GOAL[i])

def reconstruct_path(came_from, state):
    path = []
    cur = state
    while cur in came_from:
        path.append(cur)
        cur = came_from[cur]
    path.append(cur)
    return list(reversed(path))
