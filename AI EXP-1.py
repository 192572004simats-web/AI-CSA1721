from collections import deque
start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
q = deque([(start, [])])
visited = set()
while q:
    s, path = q.popleft()
    if s == goal:
        print("Solution:", path + [s])
        break
    if s in visited:
        continue
    visited.add(s)
    i = s.index(0)
    for j in [i-3, i+3, i-1, i+1]:
        if 0 <= j < 9 and (abs(i-j) != 1 or i//3 == j//3):
            t = list(s)
            t[i], t[j] = t[j], t[i]
            q.append((tuple(t), path + [s]))
