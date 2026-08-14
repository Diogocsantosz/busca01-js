soma = 0 
for i in range(10**6):
    soma += i # repete 1.000.000 de vezes 

import numpy as np

# Criando dois arrays do NumPy
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Soma vetorizada (soma elemento a elemento instantaneamente)
resultado = a + b

print(resultado)  # Saída: [5 7 9]