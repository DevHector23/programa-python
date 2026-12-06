# programa-python

Solución básica en Python del **Problema 3: Reabastecimiento de inventario**.
Fase 5 - Evaluación Final POA, curso Fundamentos de Programación (213022), UNAD.

**Estudiante:** Hector Ivan Parra Hernandez
**Grupo:** 213022_837
**Programa:** Ingeniería de Sistemas

## Qué hace el programa

Recibe una matriz de inventario con el formato
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
y muestra la cantidad exacta que se debe pedir de cada artículo.

- Si el stock actual es menor que el stock mínimo, la cantidad a pedir es
  stock mínimo menos stock actual.
- Si el stock actual es mayor o igual al stock mínimo, la cantidad a pedir es 0.

## Archivos

- `pro3.py`: código fuente de la solución.

## Cómo ejecutarlo

Requiere Python 3. En la terminal, dentro de la carpeta del proyecto:

python pro3.py

## Ejemplo de salida

======= LISTA DE REABASTECIMIENTO =======
A001 | Cuaderno: pedir 8 unidades
A002 | Lapicero: pedir 0 unidades
A003 | Resma de papel: pedir 5 unidades
A004 | Marcador: pedir 0 unidades
A005 | Carpeta: pedir 12 unidades
A006 | Calculadora: pedir 2 unidades