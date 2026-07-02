# main.py
from puzzle import GOAL
from bfs import bfs
from dfs import dfs_iterative as dfs
from astar import astar, manhattan

# Define a test start (moderate difficulty)
start = (1,2,3,4,5,6,0,7,8)  # two moves away
start2 = (1,2,3,4,5,6,7,0,8) # one move away
start3 = (2,8,3,1,6,4,7,0,5) # harder

tests = [("Easy", start2), ("Medium", start), ("Hard", start3)]

results = {}
for name, s in tests:
    print("=====", name, "=====")
    print("Start:", s)
    print("Goal :", GOAL)
    print()
    print("Running BFS...")
    import time
    t0 = time.time()
    r = bfs(s)
    t1 = time.time()
    print("BFS result:", "found" if r else "no")
    if r:
        print("Moves:", len(r['path'])-1, "Nodes:", r['nodes'], "Time:", r['time'])
    print()
    print("Running DFS...")
    r2 = dfs(s)
    print("DFS result:", "found" if r2 else "no")
    if r2:
        print("Moves:", len(r2['path'])-1, "Nodes:", r2['nodes'], "Time:", r2['time'])
    print()
    print("Running A* (Manhattan)...")
    r3 = astar(s, heuristic=manhattan)
    print("A* result:", "found" if r3 else "no")
    if r3:
        print("Moves:", len(r3['path'])-1, "Nodes:", r3['nodes'], "Time:", r3['time'])
    print("\\n")
    results[name] = {"bfs":r, "dfs":r2, "astar":r3}

# Save results to a JSON file for inclusion in report
with open("results.json","w") as f:
    import json
    json.dump(results, f, default=lambda o: None, indent=2)
print("Done. Results saved to results.json")
