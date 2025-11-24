"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_05():
    """
    Retorne una lista de tuplas con el valor maximo y minimo de la columna 2
    por cada letra de la columa 1.

    Rta/
    [('A', 9, 2), ('B', 9, 1), ('C', 9, 0), ('D', 8, 3), ('E', 9, 1)]
    """
    ruta = "files/input/data.csv"
    extremos = {}  # letra -> [min, max]

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            letra = columnas[0]
            valor = int(columnas[1])

            if letra not in extremos:
                extremos[letra] = [valor, valor]  # [min, max]
            else:
                if valor < extremos[letra][0]:
                    extremos[letra][0] = valor
                if valor > extremos[letra][1]:
                    extremos[letra][1] = valor

    # Construir lista (letra, max, min) y ordenar por letra
    resultado = []
    for letra in sorted(extremos.keys()):
        min_val, max_val = extremos[letra]
        resultado.append((letra, max_val, min_val))

    return resultado


if __name__ == "__main__":
    print(pregunta_05())