
# BFS vs A* Pathfinding Comparison

## Experimental Results

| Map | BFS Path Length | A* Path Length | BFS Explored | A* Explored |
|---|---:|---:|---:|---:|
| Simple | 8 | 8 | 21 | 21 |
| Maze | 16 | 16 | 43 | 30 |
| Complex | 24 | 24 | 45 | 26 |
| Branching | 26 | 26 | 66 | 28 |

## Analysis

Both BFS and A* found shortest paths of equal length across all four maps.

A* explored fewer cells on the maze, complex and branching maps. The largest difference occurred on the branching map, where A* explored 28 cells compared with BFS's 66.

On the simple map, both algorithms explored the same number of cells.

These experiments demonstrate that A* can reduce the search space by using the Manhattan distance heuristic to guide exploration. Its effectiveness depends on the structure of the map.

## Conclusion

BFS guarantees a shortest path in an unweighted grid but explores cells without considering their estimated distance to the goal.

A* also finds an optimal path when using the Manhattan heuristic for four-direction movement, while potentially exploring fewer cells.

The experiments show the practical benefit of heuristic-guided pathfinding on more complex maps.
