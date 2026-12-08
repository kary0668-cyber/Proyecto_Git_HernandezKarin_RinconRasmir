import json
import os

def registrar_nuevo_gasto():
    if not os.path.exists("base_datos.json"):
        with open("base_datos.json", "w", encoding="utf-8") as archivo:
            json.dump([], archivo)

    while True:
        descripcion = input("Dime la descripcion de tu producto: ").strip()
        if descripcion == "":
            print("Error: La descripcion no puede estar vacia.")
        else:
            break
        
    while True:
        categoria = input("Dime la categoria de tu producto: ").strip()
        if categoria == "":
            print("Error: La categoria no puede estar vacia.")
        else:
            break
        
        while True:
            try:
                valor = float(input("Dime el valor de tu gasto: "))
                if valor <= 0:
                    print("Error: El valor debe ser mayor que cero.")
                else:
                    break
            except ValueError:
                print("Error: Debe ingresar un valor numerico válido.")
                
        with open("base_datos.json", "r", encoding="utf-8") as archivo:
            lista_gastos = json.load(archivo)

        nuevo_gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor
        }
        lista_gastos.append(nuevo_gasto)
        
        with open("base_datos.json", "w", encoding="utf-8") as archivo:
            json.dump(lista_gastos, archivo, indent=4, ensure_ascii=False)

        print(f'Gasto "{descripcion}" registrado correctamente.')