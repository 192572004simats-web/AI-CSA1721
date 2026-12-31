colors = ['Red', 'Green', 'Blue']
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B']
}
result = {}
def color(node):
    for c in colors:
        if all(result.get(n) != c for n in graph[node]):
            result[node] = c
            return True
    return False
for node in graph:
    color(node)
print(result)
