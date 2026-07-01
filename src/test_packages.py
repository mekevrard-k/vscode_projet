import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("✅ NumPy :", np.__version__)
print("✅ Pandas :", pd.__version__)

# Exemple avec NumPy
arr = np.array([1, 2, 3, 4, 5])
print("Array :", arr)
print("Moyenne :", np.mean(arr))
print("Somme :", np.sum(arr))

# Exemple avec Pandas
data = {'Nom': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'Ville': ['Paris', 'Lyon', 'Marseille']}
df = pd.DataFrame(data)
print("\nDataFrame :")
print(df)