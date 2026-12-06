

#Mostar todos los datos registrados, descripcion, categoria y valor
#El .json es de lectura, porque solo mostrar datos ya grabados


import json
import os

def mostrar_gastos():
    if not os.path.exists("base_datos.json"):
        print("No hay gastos registrados")
        return
    with open("base_datos.json", "r", encoding="utf-8") as archivo:
        lista_gastos = json.load(archivo)
    if not lista_gastos:
        print("No hay gastos registrados")
        return
    for gasto in lista_gastos:
        print(f'{gasto["descripcion"]} | {gasto["categoria"]} | ${gasto["valor"]}')
