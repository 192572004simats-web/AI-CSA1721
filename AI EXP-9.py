graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}
h = {'A': 3, 'B': 2, 'C': 1, 'D': 0}
open_list = [(3, 0, 'A', ['A'])]
while open_list:
    open_list.sort()
    f, cost, node, path = open_list.pop(0)
    if node == 'D':
        print("Path:", path)
        print("Cost:", cost)
        break32222222222222222
    for n, w in graph[node]:
        open_list.append((cost+w+h[n], cost+w, n, path+[n]))
E
