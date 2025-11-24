"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_01():
 ruta = "files/input/data.csv"

 with open(ruta, "r") as f:
        suma=0
        for line in f: 
            columna = line.strip().split("\t") 
            suma += int(columna[1]) 

        return suma 
       
   
if __name__ == "__main__":
    print(pregunta_01())