"""Ein ganz simpler Taschenrechner als Beispiel-Codestück für die CI/CD-Pipeline."""


def add(a: float, b: float) -> float:
    """Addiert zwei Zahlen."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtrahiert b von a."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multipliziert zwei Zahlen."""
    return a * b


def divide(a: float, b: float) -> float:
    """Teilt a durch b. Wirft einen Fehler bei Division durch 0."""
    if b == 0:
        raise ValueError("Division durch 0 ist nicht erlaubt!")
    return a / b


if __name__ == "__main__":
    print("Demo: 2 + 3 =", add(2, 3))
    print("Demo: 10 / 2 =", divide(10, 2))
