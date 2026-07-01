import math

class Calculatrice:
    """Une simple calculatrice"""
    
    def additionner(self, a, b):
        return a + b
    
    def soustraire(self, a, b):
        return a - b
    
    def multiplier(self, a, b):
        return a * b
    
    def diviser(self, a, b):
        if b == 0:
            raise ValueError("Division par zéro impossible !")
        return a / b
    
    def racine_carree(self, n):
        if n < 0:
            raise ValueError("Nombre négatif !")
        return math.sqrt(n)

# Programme principal
if __name__ == "__main__":
    calc = Calculatrice()
    
    print("=" * 40)
    print("   TEST DE LA CALCULATRICE")
    print("=" * 40)
    
    print(f"5 + 3 = {calc.additionner(5, 3)}")
    print(f"10 - 4 = {calc.soustraire(10, 4)}")
    print(f"6 * 7 = {calc.multiplier(6, 7)}")
    print(f"15 / 3 = {calc.diviser(15, 3)}")
    print(f"√16 = {calc.racine_carree(16)}")
    
    print("\n" + "=" * 40)
    print("   TEST DES ERREURS")
    print("=" * 40)
    
    # Test division par zéro
    try:
        calc.diviser(10, 0)
    except ValueError as e:
        print(f"❌ Erreur capturée : {e}")
    
    # Test racine carrée négative
    try:
        calc.racine_carree(-4)
    except ValueError as e:
        print(f"❌ Erreur capturée : {e}")
    
    print("\n" + "=" * 40)
    print("   FIN DU TEST")
    print("=" * 40)