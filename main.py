
from calculator import calculate


def main() -> None:
    """Lukee lausekkeita ja säilyttää muuttujat ohjelman suorituksen ajan."""
    variables: dict[str, float] = {}
    print("Tieteellinen laskin")
    print("Kirjoita 'exit' lopettaaksesi.")

    while True:
        try:
            expression = input("Lauseke: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nOhjelma suljetaan.")
            break

        if expression.lower() == "exit":
            print("Ohjelma suljetaan.")
            break
        if not expression:
            print("Anna matemaattinen lauseke.")
            continue

        try:
            print("Tulos:", calculate(expression, variables))
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Virhe:", error)


if __name__ == "__main__":
    main()
