# Start one direction and only check the other one if we find a tree in dir 1

# x: down
# y: ->

from dataclasses import dataclass


@dataclass
class TreeSquare:
    topleft: tuple[int, int]
    topright: tuple[int, int]
    bottomleft: tuple[int, int]
    bottomright: tuple[int, int]

# Is there a smarter way than loops?
def check_square(grid: list[list[str]], first_tree: tuple[int, int]) -> list[TreeSquare]:
    res: list[TreeSquare] = []

    # start at first_tree, go down
    first_tree_x = first_tree[0]
    first_tree_y = first_tree[1]

    for xpos in range(1, len(grid) - first_tree_x):
        ground_below = grid[first_tree_x + xpos][first_tree_y]
        # found a tree below the first one
        if ground_below == "#":
            # check to the right
            if first_tree_y + xpos < len(grid[0]):
                ground_right = grid[first_tree_x][first_tree_y + xpos]
                if ground_right == "#":
                    # Check far corner
                    far_corner = grid[first_tree_x + xpos][first_tree_y + xpos]
                    if far_corner == "#":
                        res = res + [TreeSquare(first_tree, (first_tree_x, first_tree_y + xpos), (first_tree_x + xpos, first_tree_y), (first_tree_x + xpos, first_tree_y + xpos))]

    return res

def find_squares(grid: str) -> int:
    grid = [list(l) for l in grid.split()]
    squares = []
    # No need to check the last row and column - there is no space for another square
    for x in range(len(grid) - 1):
        for y in range(len(grid[0]) -1 ):
            if grid[x][y] == "#":
                squares += check_square(grid, (x, y))
    return len(squares)


if __name__ == '__main__':
    with open('day_3/input.txt', 'r') as f:
        grid = f.read()
        res = find_squares(grid)
        print(f"Number of squares: {res}")
