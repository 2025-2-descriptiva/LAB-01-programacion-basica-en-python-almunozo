"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_11():
    """
    Retorne un diccionario que contenga la suma de la columna 2 para cada
    letra de la columna 4, ordenadas alfabeticamente.

    Rta/
    {'a': 122, 'b': 49, 'c': 91, 'd': 73, 'e': 86, 'f': 134, 'g': 35}
    """
    ruta = "files/input/data.csv"
    acumulados = {}  # letra_col4 -> suma de columna2

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            valor_col2 = int(columnas[1])
            letras_col4 = columnas[3].split(",")  # p.ej. "a,b,c" -> ["a","b","c"]

            for letra in letras_col4:
                acumulados[letra] = acumulados.get(letra, 0) + valor_col2

    # Ordenar alfabéticamente por clave
    resultado = {}
    for letra in sorted(acumulados.keys()):
        resultado[letra] = acumulados[letra]

    return resultado


if __name__ == "__main__":
    print(pregunta_11())