
# Robot Path Planner

A Python project exploring how robots can find their way through environments with obstacles.

I built this project to understand pathfinding algorithms and how they can be used to find routes from a starting point to a destination. It compares two algorithms, Breadth-First Search (BFS) and A*, using grid-based maps.

## How It Works

The environment is represented as a grid loaded from a text file.

- `S` represents the starting position.
- `G` represents the goal.
- `.` represents an open cell.
- `#` represents an obstacle.
- `*` shows the path found by an algorithm.

The robot can move up, down, left and right. It cannot move through obstacles.

## Algorithms

**Breadth-First Search (BFS)**

BFS explores the grid level by level until it reaches the goal. It finds the shortest path in an unweighted grid, but may explore many cells along the way.

**A\* Search**

A* uses the cost of reaching a cell and the estimated distance to the goal to decide which cell to explore next. This project uses Manhattan distance as its heuristic.

## Technologies Used

- Python
- `collections.deque`
- `heapq`
- `pathlib`
- pytest

## Results

I tested both algorithms using four different maps.

| Map | BFS Path Length | A* Path Length | BFS Explored | A* Explored |
|---|---:|---:|---:|---:|
| Simple | 8 | 8 | 21 | 21 |
| Maze | 16 | 16 | 43 | 30 |
| Complex | 24 | 24 | 45 | 26 |
| Branching | 26 | 26 | 66 | 28 |

Both algorithms found paths of equal length across all four maps.

A* explored fewer cells on three of the four maps. The biggest difference was on the branching map, where BFS explored 66 cells while A* explored 28.

This helped me understand how using a heuristic can make pathfinding more efficient, depending on the layout of the environment.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/rejo-06/robot-path-planner.git
cd robot-path-planner
```

Run the program:

```bash
python src/planner.py
```

To run the tests:

```bash
python -m pip install pytest
python -m pytest -v
```

## Project Structure

```text
robot-path-planner/
├── maps/
│   ├── simple.txt
│   ├── maze.txt
│   ├── complex.txt
│   └── branching_maze.txt
├── src/
│   ├── __init__.py
│   └── planner.py
├── tests/
│   └── test_planner.py
├── results/
│   └── comparison.md
└── README.md
```

## What I Learned

Through this project, I gained practical experience with:

- Implementing BFS and A* from scratch.
- Working with queues and priority queues.
- Using heuristics to guide search algorithms.
- Reconstructing paths using parent relationships.
- Testing Python functions with pytest.
- Comparing algorithm performance across different environments.
