"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

def pregunta_04():
    """
    La columna 3 contiene una fecha en formato `YYYY-MM-DD`. Retorne la
    cantidad de registros por cada mes, tal como se muestra a continuación.

    Rta/
    [('01', 3),
     ('02', 4),
     ('03', 2),
     ('04', 4),
     ('05', 3),
     ('06', 3),
     ('07', 5),
     ('08', 6),
     ('09', 3),
     ('10', 2),
     ('11', 2),
     ('12', 3)]
    """
    ruta = "files/input/data.csv"
    conteo_meses = {}

    with open(ruta, "r") as f:
        for line in f:
            columnas = line.strip().split("\t")
            fecha = columnas[2]          # 'YYYY-MM-DD'
            mes = fecha.split("-")[1]    # 'MM'
            conteo_meses[mes] = conteo_meses.get(mes, 0) + 1

    # Ordenar por el mes como cadena '01', '02', ..., '12'
    resultado = sorted(conteo_meses.items())
    return resultado


if __name__ == "__main__":
    print(pregunta_04())