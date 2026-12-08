

def candidate_tiles_barcode(barcode: str, candidate: str) -> bool:
    # Repeat candidate for at least length of barcode and trim
    bclen, canlen = len(barcode), len(candidate)
    reps = bclen // canlen + (bclen % canlen > 0)
    tiled = (candidate * reps)[:bclen]

    # TODO: Optimisation: if not all barcode colours are in candidate it's a trivial False
    # check for colissions
    for i in range(bclen):
        if barcode[i] == "?":
            continue
        if barcode[i] != tiled[i]:
            return False

    return True


def restore_barcode(barcode: str) -> int:
    # Approach:
    # build the sequence from the front
    # tile the rest of the barcode
    # check for collisions
    # if collision, try again
    
    # the eligible set are all colours in the barcode (not ?)
    elset = list(set(barcode) - set('?'))
    
    # trivial cases
    if len(elset) < 2:
        return 1
    
    # TODO: Optimisation: Don't add those which are already covered - e.g. 'oo' is already covered by 'o'
    candidates = set()
    for i in range(len(barcode)):
        if barcode[i] == "?":
            # fill it in by adding every possible combo to the candidate set
            if len(candidates) > 0:
                new_candidates = set()
                for c in candidates:
                    for colour in elset:
                        new_candidates.add(c + colour)
                candidates = candidates.union(new_candidates)
            else:
                candidates = set(elset)
        else:
            if len(candidates) > 0:
                candidates = candidates.union({c + barcode[i] for c in candidates})
            else:
                candidates.add(barcode[i])

        for c in candidates:
            if candidate_tiles_barcode(barcode, c):
                return len(c)

    raise ValueError('Should not get here!')

if __name__ == '__main__':
    with open('day_4/input.txt', 'r') as f:
        lines = [l.strip() for l in f.readlines()]
        res = 0
        for l in lines:
            res += restore_barcode(l)
        print(res)
