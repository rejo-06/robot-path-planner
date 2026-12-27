
from collections import deque
from pathlib import Path
import heapq


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MAP_PATH = BASE_DIR / "maps" / "branching.txt"


def load_map(file_path):
    with open(file_path, "r") as file:
        grid = [list(line.strip()) for line in file]

    return grid


def find_positions(grid):
    start = None
    goal = None

    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == "S":
                start = (row, col)
            elif grid[row][col] == "G":
                goal = (row, col)

    return start, goal


def get_neighbours(grid, position):
    row, col = position

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbours = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(grid)
                and 0 <= new_col < len(grid[0])
                and grid[new_row][new_col] != "#"):

            neighbours.append((new_row, new_col))

    return neighbours


def reconstruct_path(parent, goal):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    explored = set()

    while queue:
        current = queue.popleft()

        if current in explored:
            continue

        explored.add(current)

        if current == goal:
            break

        for neighbour in get_neighbours(grid, current):
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = current
                queue.append(neighbour)

    if goal not in parent:
        return None, len(explored)

    return reconstruct_path(parent, goal), len(explored)


def manhattan_distance(position, goal):
    row1, col1 = position
    row2, col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)


def astar(grid, start, goal):
    priority_queue = [
        (manhattan_distance(start, goal), start)
    ]

    came_from = {start: None}
    cost_so_far = {start: 0}
    explored = set()

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current in explored:
            continue

        explored.add(current)

        if current == goal:
            break

        for neighbour in get_neighbours(grid, current):
            new_cost = cost_so_far[current] + 1

            if (neighbour not in cost_so_far
                    or new_cost < cost_so_far[neighbour]):

                cost_so_far[neighbour] = new_cost

                priority = (
                    new_cost
                    + manhattan_distance(neighbour, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (priority, neighbour)
                )

                came_from[neighbour] = current

    if goal not in came_from:
        return None, len(explored)

    return reconstruct_path(came_from, goal), len(explored)


def display_path(grid, path):
    display = [row.copy() for row in grid]

    if path:
        for row, col in path:
            if display[row][col] not in ("S", "G"):
                display[row][col] = "*"

    for row in display:
        print(" ".join(row))


def main():
    grid = load_map(MAP_PATH)
    start, goal = find_positions(grid)

    if start is None or goal is None:
        print("Error: Map must contain a start (S) and goal (G).")
        return

    bfs_path, bfs_explored = bfs(grid, start, goal)
    astar_path, astar_explored = astar(grid, start, goal)

    print("\n--- Algorithm Comparison ---")

    if bfs_path is not None:
        print("BFS path length:", len(bfs_path) - 1)
    else:
        print("BFS: No path found")

    print("BFS explored:", bfs_explored)

    if astar_path is not None:
        print("A* path length:", len(astar_path) - 1)
    else:
        print("A*: No path found")

    print("A* explored:", astar_explored)

    print("\nBFS Path:")
    display_path(grid, bfs_path)

    print("\nA* Path:")
    display_path(grid, astar_path)


if __name__ == "__main__":
    main()
