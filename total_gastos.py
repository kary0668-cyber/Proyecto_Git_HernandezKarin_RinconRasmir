

import json
import os

def mostrar_total():
    if not os.path.exists("base_datos.json"):
        print("No hay gastos registrados")
        return

    with open("base_datos.json", "r", encoding="utf-8") as archivo:
        lista_gastos = json.load(archivo)

    if not lista_gastos:
        print("No hay gastos registrados")
        return

    cantidad = len(lista_gastos)
    total = sum(-gasto["valor"] for gasto in lista_gastos)

    print(f"Gastos registrados: {cantidad}")
    print(f"Total gastado: ${total}")