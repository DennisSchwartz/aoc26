import pytest
from .squares import TreeSquare, check_square, find_squares

g1 = """
#...#
.....
.....
.....
#...#
"""
ft1 = (0, 0)
s1 = TreeSquare(
    (0, 0),
    (0, 4),
    (4, 0),
    (4, 4)
)


g2 = """
.#..#
.....
.....
.#..#
.....
"""
ft2 = (0, 1)
s2 = TreeSquare(
    (0, 1),
    (0, 4),
    (3, 1),
    (3, 4)
)

g3 = """
.....
.....
.##..
.##..
.....
"""
ft3 = (2, 1)
s3 = TreeSquare(
    (2, 1),
    (2, 2),
    (3, 1),
    (3, 2),
)

g4 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
ft4_1 = (0,0)

ft4_2 = (1,1)
s4_2 = TreeSquare(
    (1,1),
    (1,4),
    (4,1),
    (4,4),
)

test_check_square1_data = [
    (g1, ft1, [s1]),
    (g2, ft2, [s2]),
    (g3, ft3, [s3]),
    (g4, ft4_1, []),
    (g4, ft4_2, [s4_2])
]

@pytest.mark.parametrize("grid,tree,expected", test_check_square1_data)
def test_check_square1(grid: str, tree: tuple[int, int], expected: list[TreeSquare]):
    grid = [list(l) for l in grid.split()]
    res = check_square(grid, tree)

    assert len(res) == len(expected)
    for i in range(len(res)):
        exp = expected[i]
        t = res[i]
        assert t.topleft == exp.topleft
        assert t.topright == exp.topright
        assert t.bottomleft == exp.bottomleft
        assert t.bottomright == exp.bottomright


g5 = """
#..#
.##.
.##.
#..#
"""

g6 = """
#...#
.....
..#.#
.....
#.#.#
"""

g7 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

g8 = """
.##..
.##.#
.....
#.##.
..##.
"""

g9 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

g10 = """
#####
#####
#####
#####
#####
"""

test_squares_numbers_data = [
    (g1, 1),
    (g2, 1),
    (g3, 1),
    (g4, 1),
    (g5, 2),
    (g6, 2),
    (g7, 2),
    (g8, 2),
    (g9, 5),
    (g10, 30),
]

@pytest.mark.parametrize("grid,expected", test_squares_numbers_data)
def test_squares_numbers(grid, expected):
    res = find_squares(grid)

    assert res == expected
