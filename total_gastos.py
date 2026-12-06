

import json
import os

def mostrar_total():
    if not os.path.exists("base_datos.json"):
        print("No hay gastos registrados")
        return