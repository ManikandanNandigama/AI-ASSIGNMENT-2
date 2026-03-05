graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def dls(node, depth):
    if depth == 0:
        return

    print(node, end=" ")

    for neighbour in graph[node]:
        dls(neighbour, depth-1)

def iddfs(start, max_depth):
    for depth in range(max_depth):
        print("\nDepth:", depth)
        dls(start, depth)

iddfs('A', 3)