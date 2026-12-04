from .robot import travel_to_next_wp, walk_program, rearrange

def test_walk1():
    twp = 'r'
    pos = 0
    d, _ = travel_to_next_wp(twp, pos)

    assert d == 6

def test_walk2():
    twp = 'o'
    pos = 0
    d, _ = travel_to_next_wp(twp, pos)

    assert d == 1

def test_walk2():
    twp = 'o'
    pos = 1
    d, _ = travel_to_next_wp(twp, pos)

    assert d == 6


def test_0():
    distance = walk_program("obbvb")
    assert distance == 16

def test_1():
    distance = walk_program("roygbv")
    assert distance == 11

def test_2():
    distance = walk_program("vbgyor")
    assert distance == 30

def test_3():
    distance = walk_program("vvvvvv")
    assert distance == 35


def test_rearrangement_1():
    prg = 'vrvbvg'
    rearranged = rearrange(prg)

    assert rearranged == 'rvvvbg'

    distance = walk_program(rearranged)
    assert distance == 33

def test_rearrangement_2():
    prg = 'rybryb'
    rearranged = rearrange(prg)

    assert rearranged == 'rrbbyy'

    distance = walk_program(rearranged)
    assert distance == 32

def test_rearrangement_3():
    prg = 'groovyyoyo'
    rearranged = rearrange(prg)
    distance = walk_program(rearranged)
    assert distance == 55

def test_rearrangement_4():
    prg = 'roygbvroygbvroygbv'
    rearranged = rearrange(prg)
    distance = walk_program(rearranged)
    assert distance == 103
