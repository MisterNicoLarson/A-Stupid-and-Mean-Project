import math

class Calculatrice:

    def __init__(self):
        self.resultat = 0

    @staticmethod
    def isANumber(valeur, nom):
        if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
            raise TypeError(
                f"Number expected for {nom}, got {type(valeur).__name__}."
            )

    def addition(self, a, b):
        self.isANumber(a, "a")
        self.isANumber(b, "b")

        self.resultat = a + b
        return self.resultat

    def soustraction(self, a, b):
        self.isANumber(a, "a")
        self.isANumber(b, "b")

        self.resultat = a - b
        return self.resultat

    def multiplication(self, a, b):
        self.isANumber(a, "a")
        self.isANumber(b, "b")

        self.resultat = a * b
        return self.resultat

    def division(self, a, b):
        self.isANumber(a, "a")
        self.isANumber(b, "b")

        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")

        self.resultat = a / b
        return self.resultat

    def puissance(self, a, n):
        self.isANumber(a, "a")
        self.isANumber(n, "n")

        self.resultat = a ** n
        return self.resultat

    def racine_carree(self, a):
        self.isANumber(a, "a")

        if a < 0:
            raise ValueError(
                "The square root of a negative number is impossible."
            )

        self.resultat = math.sqrt(a)
        return self.resultat

    def reinitialiser(self):
        self.resultat = 0
        return self.resultat


def main():
    calc = Calculatrice()

    operations = {
        "+": calc.addition,
        "-": calc.soustraction,
        "*": calc.multiplication,
        "/": calc.division,
        "**": calc.puissance,
    }

    print("Calculator — type 'q' to exit")
    print("Operations: +, -, *, /, **, sqrt, reset")

    while True:
        saisie = input("Operation: ").strip()

        if saisie.lower() == "q":
            break

        if saisie.lower() == "reset":
            print("=", calc.reinitialiser())
            continue

        try:
            elements = saisie.split()

            # Racine carree (operation a un seul argument)
            if len(elements) == 2 and elements[0].lower() == "sqrt":
                a = float(elements[1])
                print("=", calc.racine_carree(a))
                continue

            # Operations a deux arguments
            if len(elements) != 3:
                raise ValueError("Invalid format.")

            a, op, b = elements
            a = float(a)
            b = float(b)

            if op not in operations:
                raise KeyError(f"Unknown operator: {op}")

            print("=", operations[op](a, b))

        except (ValueError, KeyError) as e:
            print("Erreur :", e)

        except (ZeroDivisionError, TypeError) as e:
            print("Erreur :", e)


if __name__ == "__main__":
    main()