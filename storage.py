# storage.py
# -*- coding: utf-8 -*-
import json
from typing import List
from models import Aparato

RUTA_POR_DEFECTO = "aparatos.json"

def guardar_aparatos(aparatos: List[Aparato], ruta: str = RUTA_POR_DEFECTO) -> None:
    """Guarda la lista de aparatos en JSON."""
    data = [a.__dict__ for a in aparatos]
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def cargar_aparatos(ruta: str = RUTA_POR_DEFECTO) -> List[Aparato]:
    """Carga aparatos desde JSON; si no existe, devuelve lista vacía."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Validación mínima por si falta algún campo: usamos dict unpacking
        aparatos = []
        for d in data:
            # valores por defecto si faltan (seguro que el JSON generado por guardar_aparatos tiene todo)
            nombre = d.get("nombre", "SinNombre")
            potencia_watts = float(d.get("potencia_watts", 0.0))
            horas_por_dia = float(d.get("horas_por_dia", 0.0))
            dias_por_mes = int(d.get("dias_por_mes", 0))
            costo_kwh = float(d.get("costo_kwh", 0.0))
            aparatos.append(Aparato(nombre, potencia_watts, horas_por_dia, dias_por_mes, costo_kwh))
        return aparatos
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        # Si el archivo está corrupto o formato incorrecto, retornamos lista vacía.
        return []
