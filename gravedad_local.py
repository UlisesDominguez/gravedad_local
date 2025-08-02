import pandas as pd
import numpy as np

# Función para calcular gravedad local
def calcular_gravedad(latitud, altitud):
    phi = np.radians(latitud)
    g = 9.780327 * (1 + 0.0053024 * np.sin(phi)**2 - 0.0000058 * np.sin(2*phi)**2)
    g -= 3.086e-6 * altitud
    return g

# Leer archivo CSV
df = pd.read_csv('datos.csv')

# Calcular gravedad para cada fila
df['gravedad'] = df.apply(lambda row: calcular_gravedad(row['latitud'], row['altitud']), axis=1)

# Guardar resultados
df.to_csv('resultados.csv', index=False)

print(df)
