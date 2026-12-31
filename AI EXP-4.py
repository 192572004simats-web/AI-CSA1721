from collections import deque

q = deque([((3,3,1), [])])
seen = set()

while q:
    (m,c,b), path = q.popleft()

    if (m,c,b) == (0,0,0):
        print(path + [(m,c,b)])
        break

    for x,y in [(1,0),(2,0),(0,1),(0,2),(1,1)]:
        a,d = (m-x,c-y) if b else (m+x,c+y)
        s = (a,d,1-b)

        if 0 <= a <= 3 and 0 <= d <= 3 and (a==0 or a>=d) and (a==3 or 3-a>=3-d):
            if s not in seen:
                seen.add(s)
                q.append((s,path+[(m,c,b)]))
