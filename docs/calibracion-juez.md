# Calibración del juez

60 ítems. Cada uno tiene una etiqueta humana fija y una etiqueta de juez fija, en cuatro ejes binarios. No ha habido una pasada de etiquetado en esta sesión: las etiquetas son el fixture que hace medible la puerta.

| Eje | Kappa | ¿Entra en la puerta? |
|---|---|---|
| fidelity | 0,8039 | sí |
| relevance | 0,8696 | sí |
| abstention | 0,8269 | sí |
| format | 0,3333 | no |

La regla es kappa mayor que 0,6. `format` se queda fuera a propósito: el fixture discrepa en ese eje y el código no baja el umbral para incluirlo.

Regenerar la tabla:

```bash
make report
```

Los valores de arriba tienen que coincidir con `reports/latest.json`. El test `tests/test_kappa.py` falla si un eje de la puerta baja de 0,6 o si `format` entra.
