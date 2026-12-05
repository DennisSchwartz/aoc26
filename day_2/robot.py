
LOOP = 'roygbv'

def move(curr_pos: int) -> int:
    return (curr_pos + 1) % len(LOOP)

def travel_to_next_wp(target_wp: str, curr_pos: int) -> int:
    # always travel at least one step
    dist = 1
    curr_pos = move(curr_pos)
    next = LOOP[curr_pos]

    while next != target_wp:
        dist += 1
        curr_pos = move(curr_pos)
        next = LOOP[curr_pos]

    return dist, curr_pos

def rearrange(program: str) -> str:
    # Move the 'r' to the end (always 6), then reverse
    sort_f = (LOOP[1:] + LOOP[0])[::-1]
    rearr = sorted(program, key=lambda x: sort_f.index(x))
    return "".join(rearr)

def walk_program(program: str) -> int:
    pos = 0
    total_dist = 0

    for target_wp in program:
        dist, pos = travel_to_next_wp(target_wp, pos)
        total_dist += dist

    return total_dist


if __name__ == '__main__':
    with open('day_2/input.txt', 'r') as f:
        program = f.readline().strip()
        total = walk_program(program)
        print(total)

        rearr = rearrange(program)
        new_total = walk_program(rearr)
        print(new_total)