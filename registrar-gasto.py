import json
import os

def registrar_nuevo_gasto():
    if not os.path.exists("base_datos.json"):
        with open("base_datos.json", "w", encoding="utf-8") as archivo:
            json.dump([], archivo)


    descripcion = str(input("Dime la descripcion de tu producto: "))
    categoria = str(input("Dime la categoria de tu producto: "))
    
    while True:
        try:
            valor = float(input("Dime el valor de tu gasto: "))
            if valor <= 0:
                print("Error: El valor debe ser mayor que cero.")
            else:
                break
        except ValueError:
            print("Error: Debe ingresar un valor numerico válido.")