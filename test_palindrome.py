import pytest
from palindrome import is_palindrome

def test_is_palindrome():
    """"Тестим корректный палиндром"""
    assert is_palindrome("казак") == True

def test_not_palindrome():
    """Тестим обычное слово"""
    assert is_palindrome("пиписька") == False

def test_upper_palindrome():
    """Тестим верхний регистр"""
    assert is_palindrome("ЗакАз") == True

def test_is_not_text_palindrome():
    """Тестим на ввод неккоректных значений"""
    assert is_palindrome("4$.") == False

def test_empty_palindrome():
    """Тестим пустую строку"""
    assert is_palindrome("") == False
