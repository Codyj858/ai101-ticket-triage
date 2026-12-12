from collections import deque

def neighbors(maze, state):
    r, c = state
    valid_moves = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
    rows = len(maze)
    cols = len(maze[0])
    result = []
    for nr, nc in valid_moves:
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != "#":
            result.append((nr, nc))

    return result

def bfs(maze, start, goal):
    frontier = deque()
    frontier.append(start)
    visited = {start}
    parent = {start: None}
    while frontier:
        current = frontier.popleft()
        if current == goal:
            break
        for n in neighbors(maze, current):
            if n not in visited:
                visited.add(n)
                parent[n] = current
                frontier.append(n)
    if goal not in parent:
        return None
    else:
        node = goal
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        path.reverse()

        return path

##if __name__ == "__main__":
    start = (0, 0)
    goal = (2, 2)
    path = bfs(maze, start, goal)
    print("BFS path:", path)##