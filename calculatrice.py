import math

class Calculatrice:

    def __init__(self):
        self.resultat = 0

    def addition(self, a, b):
        self.resultat = a + b
        return self.resultat

    def soustraction(self, a, b):
        self.resultat = a - b
        return self.resultat

    def multiplication(self, a, b):
        self.resultat = a * b
        return self.resultat

    def division(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        self.resultat = a / b
        return self.resultat

    def puissance(self, a, n):
        self.resultat = a ** n
        return self.resultat

    def racine_carree(self, a):
        if isinstance(a, bool) or not isinstance(a, (int, float)):
            raise TypeError("The square root function expects a number (int or float)")
        if a < 0:
            raise ValueError("The square root of a negative number is impossible")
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

    print("Calculator — type ‘q’ to exit")
    while True:
        saisie = input("Operation (e.g., 3 + 4):").strip()
        if saisie.lower() == "q":
            break
        try:
            a, op, b = saisie.split()
            print("=", operations[op](float(a), float(b)))
        except (ValueError, KeyError):
            print("Invalid format. Example: 3 + 4")
        except ZeroDivisionError as e:
            print("Erreur :", e)


if __name__ == "__main__":
    main()
