"""Load the AI101 search maze."""
from pathlib import Path
from search import neighbors

MAZE_FILE = Path(__file__).resolve().parent / "data" / "maze.txt"


def load_maze(path=MAZE_FILE):
    """Return (grid, start, goal).

    grid is a list of strings, one per row: "#" is a wall, "." is open floor,
    "S" is the start and "G" is the goal. start and goal are (row, column) tuples.
    """
    grid = Path(path).read_text(encoding="utf-8").splitlines()
    start = goal = None
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "S":
                start = (r, c)
            elif cell == "G":
                goal = (r, c)
    return grid, start, goal

grid, start, goal = load_maze()
print(neighbors(grid, (1, 1)))
print(neighbors(grid, (1, 2)))

def show_grid_with_path(grid, path):
    # make a mutable copy of rows
    rows = [list(r) for r in grid]
    for (r, c) in path:
        ch = rows[r][c]
        if ch not in ("S", "G", "#"):  # don’t overwrite walls/start/goal
            rows[r][c] = "*"
    # join back to strings and print
    for r in rows:
        print("".join(r))


if __name__ == "__main__":
    grid, start, goal = load_maze()
    from search import bfs, dfs
    path_bfs, explored_bfs, max_frontier_bfs = bfs(grid, start, goal)
    print("BFS path:", path_bfs)
    print("BFS path length:", len(path_bfs))
    print("BFS explored:", explored_bfs)
    print("BFS max frontier:", max_frontier_bfs) 
    show_grid_with_path(grid, path_bfs)
    path_dfs, explored_dfs, max_frontier_dfs = dfs(grid, start, goal)
    print("DFS path:", path_dfs)
    print("DFS path length:", len(path_dfs))
    print("DFS explored:", explored_dfs)
    print("DFS max frontier:", max_frontier_dfs)
    show_grid_with_path(grid, path_dfs)