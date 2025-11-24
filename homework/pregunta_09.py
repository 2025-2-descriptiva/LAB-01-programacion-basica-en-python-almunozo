"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_09():
    """
    Retorne un diccionario que contenga la cantidad de registros en que
    aparece cada clave de la columna 5.

    Rta/
    {'aaa': 13,
     'bbb': 16,
     'ccc': 23,
     'ddd': 23,
     'eee': 15,
     'fff': 20,
     'ggg': 13,
     'hhh': 16,
     'iii': 18,
     'jjj': 18}
    """
    ruta = "files/input/data.csv"
    conteos = {}  # clave -> cantidad de registros donde aparece

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            dicc_col = columnas[4]          # ej: "aaa:1,bbb:2,ccc:3"
            pares = dicc_col.split(",")

            for par in pares:
                clave = par.split(":")[0]    # "aaa"
                conteos[clave] = conteos.get(clave, 0) + 1

    # Opcional: ordenar por clave antes de retornar (para que coincida con el ejemplo)
    resultado = {}
    for clave in sorted(conteos.keys()):
        resultado[clave] = conteos[clave]

    return resultado


if __name__ == "__main__":
    print(pregunta_09())