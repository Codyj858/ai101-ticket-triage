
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
