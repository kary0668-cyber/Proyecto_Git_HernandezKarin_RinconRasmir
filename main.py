


from registrar_gasto import registrar_nuevo_gasto

while True:
    print(
"""
========================================
 MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS
========================================
1. Registrar gasto
2. Listar gastos
3. Ver total gastado
4. Salir
========================================
"""
    )
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        registrar_nuevo_gasto()
    elif opcion == "2":

    elif opcion == "3":

    elif opcion == "4":
        print("Saliendo de MiBolsillo...")
        break
    else:
        print("Opcion no valida. Intente nuevamente.")