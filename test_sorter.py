import pytest
from sorter import sort


def test_standard_package():
    assert sort(50, 50, 50, 10) == "STANDARD"


def test_bulky_by_volume():
    assert sort(200, 200, 30, 10) == "SPECIAL"


def test_bulky_by_dimension():
    assert sort(150, 40, 40, 10) == "SPECIAL"


def test_heavy_package():
    assert sort(50, 50, 50, 25) == "SPECIAL"


def test_rejected_package():
    assert sort(200, 200, 200, 25) == "REJECTED"


def test_edge_volume_limit():
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_edge_mass_limit():
    assert sort(50, 50, 50, 20) == "SPECIAL"