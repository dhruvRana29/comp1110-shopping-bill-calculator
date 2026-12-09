"""Tests for the shopping bill calculator."""

from project import calculate_subtotal, calculate_discount, calculate_tax


def test_calculate_subtotal():
    """Test the subtotal calculation."""
    assert calculate_subtotal([10, 9, 15]) == 34
    assert calculate_subtotal([50, 50]) == 100
    assert calculate_subtotal([]) == 0


def test_calculate_discount():
    """Test the discount calculation."""
    assert calculate_discount(50) == 0
    assert calculate_discount(99) == 0
    assert calculate_discount(100) == 10
    assert calculate_discount(150) == 15


def test_calculate_tax():
    """Test the sales tax calculation."""
    assert calculate_tax(100) == 5
    assert calculate_tax(90) == 4.50
    assert calculate_tax(34) == 1.70
    assert calculate_tax(0) == 0