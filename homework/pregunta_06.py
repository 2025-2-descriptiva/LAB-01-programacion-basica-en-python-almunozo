"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_06():
    """
    La columna 5 codifica un diccionario donde cada cadena de tres letras
    corresponde a una clave y el valor despues del caracter `:` corresponde al
    valor asociado a la clave. Por cada clave, obtenga el valor asociado mas
    pequeño y el valor asociado mas grande computados sobre todo el archivo.

    Rta/
    [('aaa', 1, 9),
     ('bbb', 1, 9),
     ('ccc', 1, 10),
     ('ddd', 0, 9),
     ('eee', 1, 7),
     ('fff', 0, 9),
     ('ggg', 3, 10),
     ('hhh', 0, 9),
     ('iii', 0, 9),
     ('jjj', 5, 17)]
    """
    ruta = "files/input/data.csv"
    extremos = {}  # clave -> [min, max]

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            dicc_col = columnas[4]  # ej: "aaa:1,bbb:2,ccc:3"
            pares = dicc_col.split(",")

            for par in pares:
                clave, valor_str = par.split(":")
                valor = int(valor_str)

                if clave not in extremos:
                    extremos[clave] = [valor, valor]
                else:
                    if valor < extremos[clave][0]:
                        extremos[clave][0] = valor
                    if valor > extremos[clave][1]:
                        extremos[clave][1] = valor

    # Construir lista (clave, min, max) ordenada alfabéticamente por clave
    resultado = []
    for clave in sorted(extremos.keys()):
        min_val, max_val = extremos[clave]
        resultado.append((clave, min_val, max_val))

    return resultado


if __name__ == "__main__":
    print(pregunta_06())