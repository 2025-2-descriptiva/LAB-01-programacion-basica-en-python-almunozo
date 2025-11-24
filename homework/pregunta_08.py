"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_08():
    """
    Genere una lista de tuplas, donde el primer elemento de cada tupla
    contiene el valor de la segunda columna; la segunda parte de la tupla
    es una lista con las letras (ordenadas y sin repetir letra) de la
    primera columna que aparecen asociadas a dicho valor de la segunda
    columna.

    Rta/
    [(0, ['C']),
     (1, ['B', 'E']),
     (2, ['A', 'E']),
     (3, ['A', 'B', 'D', 'E']),
     (4, ['B', 'E']),
     (5, ['B', 'C', 'D', 'E']),
     (6, ['A', 'B', 'C', 'E']),
     (7, ['A', 'C', 'D', 'E']),
     (8, ['A', 'B', 'D', 'E']),
     (9, ['A', 'B', 'C', 'E'])]
    """
    ruta = "files/input/data.csv"
    grupos = {}  # valor_col2 -> conjunto de letras

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            letra = columnas[0]
            valor = int(columnas[1])

            if valor not in grupos:
                grupos[valor] = set()
            grupos[valor].add(letra)

    # Construir lista (valor_col2, [letras_ordenadas])
    resultado = []
    for valor in sorted(grupos.keys()):
        letras_ordenadas = sorted(grupos[valor])
        resultado.append((valor, letras_ordenadas))

    return resultado


if __name__ == "__main__":
    print(pregunta_08())