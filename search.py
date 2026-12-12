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
    parent = {}
    found = False
    explored = 0
    max_frontier = 0
    while frontier:
        current = frontier.popleft()
        explored +=1
        max_frontier = max(max_frontier, len(frontier))
        if current == goal:
            found = True
            break
        for n in neighbors(maze, current):
            if n not in visited:
                visited.add(n)
                parent[n] = current
                frontier.append(n)
    if not found:
        return None
    else:
        node = goal
        path = []
        while node in parent:
            path.append(node)
            node = parent[node]
        path.append(start)
        path.reverse()

        return path, explored, max_frontier

def dfs(maze, start, goal):
    frontier = [start]
    visited = {start}
    parent = {}
    found = False
    explored = 0
    max_frontier = 0
    while frontier:
        current = frontier.pop()
        explored +=1
        max_frontier = max(max_frontier, len(frontier))
        if current == goal:
            found = True
            break
        for n in neighbors(maze, current):
            if n not in visited:
                visited.add(n)
                parent[n] = current
                frontier.append(n)
    if not found:
            return None
    else:
        node = goal
        path = []
        while node in parent:
            path.append(node)
            node = parent[node]
        path.append(start)
        path.reverse()

        return path, explored, max_frontier


##if __name__ == "__main__":
    start = (0, 0)
    goal = (2, 2)
    path = bfs(maze, start, goal)
    print("BFS path:", path)##