def calculer_somme(a, b):
    resultat = a + b
    return resultat

def calculer_produit(a, b):
    resultat = a * b
    return resultat

# Programme principal
x = 5
y = 10

print("Début du programme")
somme = calculer_somme(x, y)
print(f"Somme : {somme}")

produit = calculer_produit(x, y)
print(f"Produit : {produit}")

print("Fin du programme")