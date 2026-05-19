import pytest


# ── Utility functions (would normally be imported) ──────────────────────────

def add(a, b):
    return a + b

def is_palindrome(s: str) -> bool:
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def flatten(lst: list) -> list:
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def celsius_to_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32


# ── Tests ────────────────────────────────────────────────────────────────────

class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -1) == -2

    def test_mixed(self):
        assert add(-5, 10) == 5

    def test_floats(self):
        assert add(1.5, 2.5) == pytest.approx(4.0)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("never odd or even") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Madam") is True


class TestFlatten:
    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested(self):
        assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2, 3]]]) == [1, 2, 3]


class TestCelsiusToFahrenheit:
    def test_freezing(self):
        assert celsius_to_fahrenheit(0) == pytest.approx(32.0)

    def test_boiling(self):
        assert celsius_to_fahrenheit(100) == pytest.approx(212.0)

    def test_body_temp(self):
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6)

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0)