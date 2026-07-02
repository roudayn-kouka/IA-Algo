# utils.py
from puzzle import GOAL
def pretty(state):
    s = ""
    for i in range(9):
        v = state[i]
        s += "_" if v==0 else str(v)
        if (i+1)%3==0:
            s += "\\n"
        else:
            s += " "
    return s
