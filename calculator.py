

"""Matemaattisten lausekkeiden jäsentäminen ja evaluointi."""

import math
import re


# Potenssi on oikealle assosiatiivinen; NEG on unaarinen miinus.
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "NEG": 3, "^": 4}
RIGHT_ASSOCIATIVE = {"NEG", "^"}
FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log,
    "log10": math.log10,
    "abs": abs,
}
NUMBER_PATTERN = re.compile(r"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)\Z")


def is_number(token: str) -> bool:
    """Palauttaa True, jos token on kelvollinen kokonais- tai desimaaliluku."""
    return NUMBER_PATTERN.fullmatch(token) is not None


def is_variable(token: str) -> bool:
    """Palauttaa True, jos token on yhden merkin muuttuja välillä a-z."""
    return len(token) == 1 and "a" <= token <= "z"


def tokenize(expression: str) -> list[str]:
    """Jakaa lausekkeen numeroihin, operaattoreihin, muuttujiin ja funktioihin.

    Args:
        expression: Käsiteltävä infix-lauseke.

    Returns:
        Lausekkeen tokenit järjestyksessä.

    Raises:
        ValueError: Jos syötteessä on tuntematon merkki tai virheellinen luku.
    """
    tokens = []
    index = 0

    while index < len(expression):
        char = expression[index]
        if char.isspace():
            index += 1
            continue

        if char in "0123456789.":
            start = index
            while index < len(expression) and expression[index] in "0123456789.":
                index += 1
            number = expression[start:index]
            if not is_number(number):
                raise ValueError(f"Virheellinen luku: {number}")
            tokens.append(number)
            continue

        if "a" <= char <= "z":
            start = index
            while index < len(expression) and (
                "a" <= expression[index] <= "z" or expression[index].isdigit()
            ):
                index += 1
            identifier = expression[start:index]
            if not (is_variable(identifier) or identifier in FUNCTIONS):
                raise ValueError(f"Tuntematon tunniste: {identifier}")
            tokens.append(identifier)
            continue

        if char in "+-*/^()":
            tokens.append(char)
        else:
            raise ValueError(f"Tuntematon merkki: {char}")
        index += 1

    return tokens


def _should_pop(top: str, current: str) -> bool:
    """Tarkistaa Shunting-yard-algoritmin operaattorien pinojärjestyksen."""
    if top not in PRECEDENCE:
        return False
    if current in RIGHT_ASSOCIATIVE:
        return PRECEDENCE[top] > PRECEDENCE[current]
    return PRECEDENCE[top] >= PRECEDENCE[current]


def to_postfix(tokens: list[str]) -> list[str]:
    """Muuntaa infix-tokenit postfix-muotoon Shunting-yard-algoritmilla.

    Args:
        tokens: Tokenisoitu matemaattinen lauseke.

    Returns:
        Tokenit postfix-järjestyksessä.

    Raises:
        ValueError: Jos lauseke on rakenteeltaan virheellinen.
    """
    output = []
    operators = []
    expect_operand = True

    for index, token in enumerate(tokens):
        if is_number(token) or is_variable(token):
            if not expect_operand:
                raise ValueError("Operaattori puuttuu")
            output.append(token)
            expect_operand = False

        elif token in FUNCTIONS:
            if not expect_operand or index + 1 == len(tokens) or tokens[index + 1] != "(":
                raise ValueError("Funktion jälkeen on oltava sulkulauseke")
            operators.append(token)

        elif token in {"+", "-", "*", "/", "^"}:
            if expect_operand:
                if token != "-":
                    raise ValueError("Virheellinen operaattori")
                # Etuliitteinen miinus ei poista keskeneräisiä operaattoreita pinosta.
                operators.append("NEG")
                continue

            while operators and _should_pop(operators[-1], token):
                output.append(operators.pop())
            operators.append(token)
            expect_operand = True

        elif token == "(":
            if not expect_operand:
                raise ValueError("Operaattori puuttuu")
            operators.append(token)

        elif token == ")":
            if expect_operand:
                raise ValueError("Virheellinen sulkulauseke")
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if not operators:
                raise ValueError("Sulkeva sulku ilman avaavaa sulkua")
            operators.pop()
            if operators and operators[-1] in FUNCTIONS:
                output.append(operators.pop())
            expect_operand = False

        else:
            raise ValueError(f"Tuntematon token: {token}")

    if expect_operand:
        raise ValueError("Keskeneräinen lauseke")

    while operators:
        operator = operators.pop()
        if operator == "(":
            raise ValueError("Avaava sulku ilman sulkevaa sulkua")
        output.append(operator)
    return output


def evaluate_postfix(tokens: list[str], variables: dict[str, float] | None = None) -> float:
    """Evaluoi postfix-lausekkeen pinon avulla.

    Args:
        tokens: Postfix-lausekkeen tokenit.
        variables: Muuttujien nimet ja niiden arvot.

    Returns:
        Lausekkeen laskettu arvo.

    Raises:
        ValueError: Jos lauseke tai funktion argumentti ei ole kelvollinen.
        ZeroDivisionError: Jos lausekkeessa jaetaan nollalla.
    """
    values = {} if variables is None else variables
    stack: list[float] = []

    for token in tokens:
        if is_number(token):
            stack.append(float(token))
        elif is_variable(token):
            if token not in values:
                raise ValueError(f"Muuttujaa {token} ei ole määritelty")
            stack.append(values[token])
        elif token == "NEG":
            if not stack:
                raise ValueError("Virheellinen lauseke")
            stack.append(-stack.pop())
        elif token in FUNCTIONS:
            if not stack:
                raise ValueError("Funktion argumentti puuttuu")
            operand = stack.pop()
            stack.append(float(FUNCTIONS[token](operand)))
        elif token in {"+", "-", "*", "/", "^"}:
            if len(stack) < 2:
                raise ValueError("Virheellinen lauseke")
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                result = left + right
            elif token == "-":
                result = left - right
            elif token == "*":
                result = left * right
            elif token == "/":
                result = left / right
            else:
                result = math.pow(left, right)
            stack.append(result)
        else:
            raise ValueError(f"Tuntematon token: {token}")

    if len(stack) != 1:
        raise ValueError("Virheellinen lauseke")
    return stack[0]


def calculate(expression: str, variables: dict[str, float] | None = None) -> float:
    """Laskee matemaattisen lausekkeen, tarvittaessa tallentaa muuttujan.

    Args:
        expression: Infix-lauseke tai yhden muuttujan sijoitus (esim. a=2+3).
        variables: Valinnainen muuttujien tila, jota voidaan käyttää useissa laskuissa.

    Returns:
        Lasketun lausekkeen arvo.

    Raises:
        ValueError: Jos sijoitus tai lauseke on virheellinen.
    """
    values = {} if variables is None else variables
    if "=" in expression:
        if expression.count("=") != 1:
            raise ValueError("Virheellinen sijoitus")
        name, expression = (part.strip() for part in expression.split("=", 1))
        if not is_variable(name):
            raise ValueError("Muuttujan nimen tulee olla yksi kirjain väliltä a-z")
        result = evaluate_postfix(to_postfix(tokenize(expression)), values)
        values[name] = result
        return result

    return evaluate_postfix(to_postfix(tokenize(expression)), values)


