
from src.planner import (
    bfs,
    astar,
    get_neighbours,
    find_positions,
    manhattan_distance
)


def test_find_positions():
    grid = [
        list("S.."),
        list(".#."),
        list("..G")
    ]

    start, goal = find_positions(grid)

    assert start == (0, 0)
    assert goal == (2, 2)


def test_get_neighbours():
    grid = [
        list("S.."),
        list(".#."),
        list("..G")
    ]

    neighbours = get_neighbours(grid, (0, 0))

    assert (1, 0) in neighbours
    assert (0, 1) in neighbours
    assert len(neighbours) == 2


def test_manhattan_distance():
    assert manhattan_distance((0, 0), (3, 4)) == 7


def test_bfs_finds_shortest_path():
    grid = [
        list("S.."),
        list(".#."),
        list("..G")
    ]

    path, explored = bfs(grid, (0, 0), (2, 2))

    assert path is not None
    assert len(path) - 1 == 4
    assert explored > 0


def test_astar_finds_shortest_path():
    grid = [
        list("S.."),
        list(".#."),
        list("..G")
    ]

    path, explored = astar(grid, (0, 0), (2, 2))

    assert path is not None
    assert len(path) - 1 == 4
    assert explored > 0


def test_bfs_no_path():
    grid = [
        list("S#G")
    ]

    path, explored = bfs(grid, (0, 0), (0, 2))

    assert path is None


def test_astar_no_path():
    grid = [
        list("S#G")
    ]

    path, explored = astar(grid, (0, 0), (0, 2))

    assert path is None
