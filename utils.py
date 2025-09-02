# utils.py
# -*- coding: utf-8 -*-
from models import Aparato
from typing import List

def pedir_aparato_interactivo() -> Aparato:
    """Pide datos por consola y devuelve un objeto Aparato."""
    print("\n--- Agregar nuevo aparato ---")
    nombre = input("Nombre del aparato: ").strip() or "SinNombre"
    while True:
        try:
            potencia = float(input("Potencia (Watts): ").strip())
            break
        except ValueError:
            print("Valor inválido. Ingrese un número para la potencia.")
    while True:
        try:
            horas = float(input("Horas por día: ").strip())
            break
        except ValueError:
            print("Valor inválido. Ingrese un número para las horas por día.")
    while True:
        try:
            dias = int(input("Días por mes que se usa (ej. 30): ").strip())
            break
        except ValueError:
            print("Valor inválido. Ingrese un entero para los días por mes.")
    while True:
        try:
            costo_kwh = float(input("Costo por kWh (ej: 0.15): ").strip())
            break
        except ValueError:
            print("Valor inválido. Ingrese un número decimal para el costo por kWh.")
    return Aparato(nombre, potencia, horas, dias, costo_kwh)

def mostrar_tabla(aparatos: List[Aparato]) -> None:
    """Muestra una tabla sencilla en consola con los aparatos."""
    if not aparatos:
        print("\nNo hay aparatos registrados.")
        return
    print("\nListado de aparatos (ordenado por consumo):")
    print(f"{'Nombre':25} {'Pot (W)':>8} {'h/d':>6} {'d/m':>6} {'kWh/m':>10} {'Costo':>10}")
    print('-' * 72)
    for a in aparatos:
        print(f"{a.nombre:25} {a.potencia_watts:8.1f} {a.horas_por_dia:6.1f} {a.dias_por_mes:6d} {a.consumo_kwh():10.2f} {a.costo_mensual():10.2f}")
