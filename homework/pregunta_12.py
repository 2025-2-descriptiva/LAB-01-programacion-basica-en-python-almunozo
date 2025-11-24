"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_12():
    """
    Genere un diccionario que contenga como clave la columna 1 y como valor
    la suma de los valores de la columna 5 sobre todo el archivo.

    Rta/
    {'A': 177, 'B': 187, 'C': 114, 'D': 136, 'E': 324}
    """
    ruta = "files/input/data.csv"
    acumulados = {}  # letra_col1 -> suma de valores de col5

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            letra = columnas[0]
            col5 = columnas[4]              # p.ej. "aaa:1,bbb:2,ccc:3"
            pares = col5.split(",")

            suma_valores = 0
            for par in pares:
                _, valor_str = par.split(":")
                suma_valores += int(valor_str)

            acumulados[letra] = acumulados.get(letra, 0) + suma_valores

    # Ordenar alfabéticamente por letra
    resultado = {}
    for letra in sorted(acumulados.keys()):
        resultado[letra] = acumulados[letra]

    return resultado


if __name__ == "__main__":
    print(pregunta_12())