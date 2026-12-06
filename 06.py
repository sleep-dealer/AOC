import sys
from collections import defaultdict, deque
data = sys.stdin.read().strip()

lines = data.split("\n")

graph = defaultdict(set)
for first, *rest in (line.replace("-", " ").replace(",", " ").split() for line in lines):
    for x in rest:
        graph[first].add(x)
        graph[x].add(first)

nodes = set(graph)
while len(nodes) > 1:
    nodes = {x for x in nodes if len(graph[x] & nodes) >= 4}
print(nodes)

def bfs(start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        id = queue.popleft()
        for next_id in graph[id]:
            if next_id not in dist:
                dist[next_id] = dist[id] + 1
                queue.append(next_id)
    return dist

corners = [x for x in graph if len(graph[x]) == 2]

a = corners[0]
dist_a = bfs(a)

opposite = max(corners, key=dist_a.get)
b = next(x for x in corners if x not in (a, opposite))
dist_b = bfs(b)

w = dist_a[b]

def coords(n):
    return (dist_a[n] + dist_b[n] - w) // 2, (dist_a[n] - dist_b[n] + w) // 2

anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def find(light_id):
    for swap in (False, True):
        for x_sign in (1, -1):
            for y_sign in (1, -1):
                def true_coords(n):
                    x, y = coords(n)
                    if swap:
                        x, y = y, x
                    return x_sign * x, y_sign * y
                dx = anchors["1"][0] - true_coords("1")[0]
                dy = anchors["1"][1] - true_coords("1")[1]
                valid = True
                for an in anchors:
                    if (true_coords(an)[0] + dx, true_coords(an)[1] + dy) != anchors[an]:
                        valid = False
                        break
                if valid:
                    x, y = true_coords(light_id)
                    return x + dx, y + dy
print(find("2026"))