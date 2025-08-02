# Cálculo de Gravedad Local

Esta app calcula la gravedad local en distintas ciudades usando su latitud y altitud.

## Archivos

- `gravedad_local.py`: cálculo básico y guardado en CSV.
- `app.py`: aplicación web en Streamlit.
- `datos.csv`: archivo de ejemplo.
- `requirements.txt`: dependencias para correr la app.

## Fórmula utilizada

```math
g(φ, h) = 9.780327(1 + 0.0053024 sin²φ - 0.0000058 sin²(2φ)) - 3.086×10⁻⁶ h
```

## Cómo usar en Streamlit Cloud

1. Subir este repo a GitHub.
2. Ir a [streamlit.io/cloud](https://streamlit.io/cloud).
3. Seleccionar este repo y apuntar a `app.py`.
