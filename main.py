# main.py
# -*- coding: utf-8 -*-
from models import RegistroAparatos
from utils import pedir_aparato_interactivo, mostrar_tabla
from storage import guardar_aparatos, cargar_aparatos

def main():
    registro = RegistroAparatos()

    # Cargar datos si existen
    cargados = cargar_aparatos()
    for c in cargados:
        registro.agregar(c)

    print("\n=== Sistema de control de consumo eléctrico - Parcial ===")

    while True:
        print("\nOpciones:")
        print(" 1) Agregar aparato")
        print(" 2) Mostrar resumen ordenado")
        print(" 3) Eliminar todos los aparatos")
        print(" 4) Guardar y salir")
        print(" 5) Salir sin guardar")
        opcion = input("Seleccione opción (1-5): ").strip()

        if opcion == '1':
            a = pedir_aparato_interactivo()
            registro.agregar(a)
            print(f"Aparato '{a.nombre}' agregado.")
        elif opcion == '2':
            registro.ordenar_por_consumo()
            mostrar_tabla(registro.aparatos)
            print("\n" + registro.generar_resumen())
        elif opcion == '3':
            confirm = input("Seguro que desea eliminar todos los aparatos? (s/n): ").strip().lower()
            if confirm == 's':
                registro.aparatos.clear()
                print("Lista de aparatos vaciada.")
            else:
                print("Operación cancelada.")
        elif opcion == '4':
            guardar_aparatos(registro.aparatos)
            print("Datos guardados en 'aparatos.json'. Saliendo...")
            break
        elif opcion == '5':
            print("Saliendo sin guardar...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == '__main__':
    main()
