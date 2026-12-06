"""
Nombre del estudiante: Hector Ivan Parra Hernandez
Grupo: 213022_837
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario
"""

# Matriz de inventario. Cada fila tiene el formato:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapicero", 50, 30],
    ["A003", "Resma de papel", 5, 10],
    ["A004", "Marcador", 15, 15],
    ["A005", "Carpeta", 0, 12],
    ["A006", "Calculadora", 3, 5],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que se debe pedir de un artículo.

    Parámetros:
        stock_actual (int): unidades disponibles en este momento.
        stock_minimo (int): unidades mínimas que debe tener el inventario.

    Retorna:
        int: stock_minimo - stock_actual si el stock actual es menor que el
        mínimo; 0 si el stock actual es mayor o igual al mínimo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(inventario):
    """Imprime la lista de artículos con la cantidad que se debe solicitar.

    Parámetros:
        inventario (list): matriz con filas
            [código, nombre, stock actual, stock mínimo requerido].

    Si una fila tiene datos que no son válidos, se informa el problema y se
    continúa con la siguiente fila.
    """
    print("======= LISTA DE REABASTECIMIENTO =======")
    for articulo in inventario:
        try:
            codigo = articulo[0]
            nombre = articulo[1]
            stock_actual = int(articulo[2])
            stock_minimo = int(articulo[3])
            if stock_actual < 0 or stock_minimo < 0:
                raise ValueError("el stock no puede ser negativo")
        except IndexError:
            print(f"Fila {articulo}: faltan datos. Se omite.")
            continue
        except (ValueError, TypeError) as error:
            print(f"Fila {articulo}: datos no válidos ({error}). Se omite.")
            continue

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{codigo} | {nombre}: pedir {cantidad} unidades")


if __name__ == "__main__":
    mostrar_reabastecimiento(INVENTARIO)