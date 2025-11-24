"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_10():
    """
    Retorne una lista de tuplas que contenga, por cada registro, la letra de la
    columna 1 y la cantidad de elementos de las columnas 4 y 5.

    Rta/
    [('E', 3, 5),
     ('A', 3, 4),
     ...
     ('E', 2, 3),
     ('E', 3, 3)]
    """
    ruta = "files/input/data.csv"
    resultado = []

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            letra = columnas[0]

            # Columna 4: lista separada por comas
            col4 = columnas[3]
            elementos_col4 = col4.split(",")
            n_col4 = len(elementos_col4)

            # Columna 5: diccionario codificado como pares clave:valor separados por comas
            col5 = columnas[4]
            elementos_col5 = col5.split(",")
            n_col5 = len(elementos_col5)

            resultado.append((letra, n_col4, n_col5))

    return resultado


if __name__ == "__main__":
    print(pregunta_10())