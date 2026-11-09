# Time: O(V + E).
# Space: O(V).
# BFS explores nodes level by level and stores each node's parent.

def shortest_path(graph, start, goal):

    if start not in graph or goal not in graph:
        return []

    queue = [start]
    pointer = 0

    visited = {start: None}

    # A list with an index pointer avoids pop(0), which shifts
    # all remaining elements and takes O(n) time.

    while pointer < len(queue):
        current = queue[pointer]
        pointer += 1

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = visited[node]

            path.reverse()
            return path

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited[neighbour] = current
                queue.append(neighbour)

    return []


# Time: O(V + E).
# Space: O(V).
# A visited dictionary prevents repeatedly exploring nodes.

def reachable(graph, start):

    if start not in graph:
        return 0

    visited = {start: True}
    stack = [start]

    while stack:
        current = stack.pop()

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited[neighbour] = True
                stack.append(neighbour)

    return len(visited)


# Time: O(V + E).
# Space: O(V).
# Three DFS states distinguish unvisited, active and completed nodes.

def has_cycle(graph):

    state = {}

    def visit(node):
        state[node] = 1

        for neighbour in graph.get(node, []):

            if state.get(neighbour, 0) == 1:
                return True

            if state.get(neighbour, 0) == 0:
                if visit(neighbour):
                    return True

        state[node] = 2
        return False

    for node in graph:
        if state.get(node, 0) == 0:
            if visit(node):
                return True

    return False


# Bonus: Return every shortest path.

def all_shortest_paths(graph, start, goal):

    if start not in graph or goal not in graph:
        return []

    distances = {start: 0}
    parents = {start: []}

    queue = [start]
    pointer = 0

    while pointer < len(queue):
        current = queue[pointer]
        pointer += 1

        for neighbour in graph[current]:
            new_distance = distances[current] + 1

            if neighbour not in distances:
                distances[neighbour] = new_distance
                parents[neighbour] = [current]
                queue.append(neighbour)

            elif distances[neighbour] == new_distance:
                parents[neighbour].append(current)

    if goal not in distances:
        return []

    def build_paths(node):
        if node == start:
            return [[start]]

        paths = []

        for parent in parents[node]:
            for path in build_paths(parent):
                paths.append(path + [node])

        return paths

    return build_paths(goal)


# shortest_path(graph, "A", "F")   # ["A", "B", "D", "F"]  (any shortest path is fine)
# shortest_path(graph, "A", "A")   # ["A"]
# shortest_path(graph, "F", "A")   # []
# reachable(graph, "A")            # 6
# reachable(graph, "C")            # 4
# has_cycle(graph)                 # False
# has_cycle({"X": ["Y"], "Y": ["X"]})   # True

