import pytest
from src.compoze import calculate
from src.errors import CalcError, are_tokens_valid, is_input_valid
from src.calc_rpn import calculate_rpn


def test_no_brackets():
    assert calculate("-8 // 2**2") == -2
    assert calculate("4/3 * -2 * 0.3 - -7 % 5") == -3.8
    assert calculate("3*7 - 9/2 + -1") == 15.5


def test_brackets():
    assert calculate("(17 % 10) // (5 - 3) ** 2") == 1
    assert calculate("((5**2+ 6) - (1 //3 % -2) *7) % 4") == 3.0
    assert (
        calculate("(((7)) // 3) **-3 + (100 / (12 - 3*(4 -1)))") == 33.458333333333336
    )


def test_brackets_and_unar():
    assert calculate("-(+(-1+(25- -4%3))) + +30//6-(5**-(2))") == -17.04
    assert calculate("-((10 + -20 // 5) **-2)") == -0.027777777777777776
    assert calculate("+(+18 % 5) ** -(1 - 3)") == 9.0
    assert calculate("2 * (1 - (16 ** 0.5) ** -(5 % 3))") == 1.875


def test_edges():
    assert calculate("8") == 8
    assert calculate("-(-7)") == 7
    assert calculate("-(+3)") == -3


def test_errors_empty():
    with pytest.raises(CalcError):
        calculate("")
        calculate("()")


def test_errors_division():
    with pytest.raises(CalcError):
        calculate("8 / 0")
        calculate("8 // 0")
        calculate("8.8 // 1")
        calculate("8 % 1.1")


def test_errors_order():
    with pytest.raises(CalcError):
        calculate("-3 4")
        calculate("8 7 //")
        calculate("4 ** -0.5")
        calculate("12(*3)")


def test_errors_amount():
    with pytest.raises(CalcError):
        calculate("1 - 2 3")
        calculate("2 + 2 -")
        calculate("3 * 2 ** (1 + )")
        calculate("--34")


def test_are_tokens_valid():
    with pytest.raises(CalcError):
        are_tokens_valid([("*", None), ("NUM", 3.0), ("NUM", 5.5)])
        are_tokens_valid([("-(", None), ("%", None), ("NUM", 4.5), (")", None)])


def test_calculate_rpn():
    assert calculate_rpn("5 6 - 7 + 8 *") == 48
    with pytest.raises(CalcError):
        calculate_rpn("5 6 7 + 8 *")


def test_is_input_valid():
    with pytest.raises(CalcError):
        is_input_valid("((()")
        is_input_valid(")))()))")
