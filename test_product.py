import pytest

from product import Product


def test_negative_price_raises_value_error():
    with pytest.raises(ValueError):
        Product("Milk", "MLK001", -1, 5)


def test_non_number_price_raises_type_error():
    with pytest.raises(TypeError):
        Product("Milk", "MLK001", "abc", 5)


def test_negative_quantity_raises_value_error():
    with pytest.raises(ValueError):
        Product("Milk", "MLK001", 1.25, -3)


def test_float_quantity_raises_type_error():
    with pytest.raises(TypeError):
        Product("Milk", "MLK001", 1.25, 2.5)


def test_invalid_sku_raises_value_error():
    with pytest.raises(ValueError):
        Product("Milk", "12", 1.25, 5)


def test_line_value():
    assert Product("Milk", "MLK001", 1.25, 12).line_value == 15.0


def test_low_stock_flag():
    assert Product("Bread", "BRD002", 0.90, 3).is_low_stock is True
    assert Product("Milk", "MLK001", 1.25, 5).is_low_stock is False


def test_from_csv_line():
    p = Product.from_csv_line("Milk,MLK001,1.25,12")
    assert p.name == "Milk"
    assert p.quantity == 12