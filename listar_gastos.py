

#Mostar todos los datos registrados, descripcion, categoria y valor
#El .json es de lectura, porque solo mostrar datos ya grabados


import json
import os

def mostrar_gastos():
    if not os.path.exists("base_datos.json"):
        print("No hay gastos registrados")
        return