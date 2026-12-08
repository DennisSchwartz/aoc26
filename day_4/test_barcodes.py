import pytest
from day_4.barcodes import candidate_tiles_barcode, restore_barcode


barcodes: list[tuple[str, int]] = [
    ("o??v???y", 5),
    ("???", 1),
    ("??b?????", 1),
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("??bg?v??", 4),
]


# if the current pattern 'tiles' the rest of the sequence we're done

# @pytest.mark.skip()
@pytest.mark.parametrize("barcode,min_instructions", barcodes)
def test_restore_barcode(barcode, min_instructions):
    res = restore_barcode(barcode)

    assert res == min_instructions


def test_candidate_tiles_barcode():
    barcode = 'o??v???y'

    candidate = "o"
    tiles = candidate_tiles_barcode(barcode, candidate)
    assert not tiles

    candidate = "ov"
    tiles = candidate_tiles_barcode(barcode, candidate)
    assert not tiles

    candidate = "ovyvo"
    tiles = candidate_tiles_barcode(barcode, candidate)
    assert tiles


    barcode = "??bg?v??"
    candidate = "bvbg"
    tiles = candidate_tiles_barcode(barcode, candidate)
    assert tiles
