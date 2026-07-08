import pytest
from salary_script import salary

def test_standard_salary():
    """Тест стандартного расчета: 160 часов, ставка 500, бонус 10000"""
    assert salary(160, 500, 10000) == 90000.0

def test_zero_bonus():
    """Тест расчета без бонуса"""
    assert salary(40, 300, 0) == 12000.0

def test_float_values():
    """Тест работы с дробными числами (например, полчаса работы)"""
    assert salary(20.5, 400, 1500.50) == pytest.approx(9700.00)

def test_all_zeros():
    """Тест, если сотрудник ничего не отработал и не получил бонусов"""
    assert salary(0, 0, 0) == 0.0
