"""Laskimen tokenisoinnin, jäsentämisen, laskennan ja virheiden testit."""

import math
import subprocess
import sys
from pathlib import Path

import pytest
from calculator import calculate, evaluate_postfix, to_postfix, tokenize


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2+3", ["2", "+", "3"]),
        ("12+35*4", ["12", "+", "35", "*", "4"]),
        ("(12 + 3) * 4", ["(", "12", "+", "3", ")", "*", "4"]),
        ("2.5+.25", ["2.5", "+", ".25"]),
        ("a+2*b", ["a", "+", "2", "*", "b"]),
        ("sqrt(81)", ["sqrt", "(", "81", ")"]),
    ],
)
def test_tokenize(expression, expected):
    """Tokenisointi erottelee erityyppiset syötteet oikein."""
    assert tokenize(expression) == expected


def test_tokenize_rejects_unknown_character():
    """Tuntematon merkki hylätään."""
    with pytest.raises(ValueError):
        tokenize("2@3")


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2+3*4", ["2", "3", "4", "*", "+"]),
        ("(2+3)*4", ["2", "3", "+", "4", "*"]),
        ("-2^2", ["2", "2", "^", "NEG"]),
        ("2^-2", ["2", "2", "NEG", "^"]),
        ("sqrt(9)+2", ["9", "sqrt", "2", "+"]),
    ],
)
def test_to_postfix(expression, expected):
    """Operaattoreiden prioriteetit ja funktiot muuntuvat oikein."""
    assert to_postfix(tokenize(expression)) == expected


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2+3*4", 14),
        ("(2+3)*4", 20),
        ("10/4", 2.5),
        ("2.5+3.5", 6),
        (".5+1.", 1.5),
        ("-5+3", -2),
        ("2*(-3)", -6),
        ("10-(-5)", 15),
        ("-(2+3)", -5),
        ("--3", 3),
        ("2^3^2", 512),
        ("-2^2", -4),
        ("(-2)^2", 4),
        ("2^-2", 0.25),
        ("2^-3^2", 2 ** -9),
        ("sqrt(81)", 9),
        ("abs(-4)", 4),
        ("sin(0)", 0),
        ("cos(0)", 1),
        ("log(1)", 0),
        ("log10(100)", 2),
        ("sqrt(4+5)", 3),
        ("sin(cos(0)-1)", 0),
    ],
)
def test_calculate(expression, expected):
    """Kokonaislaskennan tuloksia verrataan tunnettuihin tuloksiin."""
    assert calculate(expression) == pytest.approx(expected)


def test_calculate_trigonometry_uses_radians():
    """Trigonometriset funktiot käyttävät radiaaneja."""
    assert calculate("sin(1)") == pytest.approx(math.sin(1))


def test_variable_lifecycle():
    """Muuttujia voidaan sijoittaa, käyttää ja päivittää useassa laskussa."""
    variables = {}
    assert calculate("a=10", variables) == 10
    assert calculate("b=5", variables) == 5
    assert calculate("a+b*2", variables) == 20
    assert calculate("c=a+b*2", variables) == 20
    assert calculate("-a+c", variables) == 10
    assert calculate("a=a+1", variables) == 11
    assert variables == {"a": 11, "b": 5, "c": 20}

