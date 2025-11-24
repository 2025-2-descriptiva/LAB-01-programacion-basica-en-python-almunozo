"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_07():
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
    ruta_archivo = "files/input/data.csv"
    grupos = {}

    with open(ruta_archivo, "r") as archivo:
        for linea in archivo:
            campos = linea.strip().split("\t")  # usar tabulador como separador
            if campos:
                valor_col2 = int(campos[1])  # segunda columna (numérico)
                letra_col1 = campos[0]       # primera columna (letra)
                if valor_col2 not in grupos:
                    grupos[valor_col2] = [letra_col1]
                else:
                    grupos[valor_col2].append(letra_col1)

    resultado = sorted(grupos.items())
    return resultado


if __name__ == "__main__":
    print(pregunta_07())