# models.py
# -*- coding: utf-8 -*-
from dataclasses import dataclass, field
from typing import List

@dataclass
class Aparato:
    nombre: str
    potencia_watts: float  # potencia en Watts
    horas_por_dia: float   # horas de uso por día
    dias_por_mes: int      # días al mes que se usa
    costo_kwh: float       # costo por kWh en la moneda local

    def consumo_kwh(self) -> float:
        """
        Calcula el consumo mensual en kWh.
        fórmula: (potencia_watts / 1000) * horas_por_dia * dias_por_mes
        """
        return (self.potencia_watts / 1000.0) * self.horas_por_dia * self.dias_por_mes

    def costo_mensual(self) -> float:
        """Calcula el costo mensual en la moneda local."""
        return self.consumo_kwh() * self.costo_kwh

    def resumen(self) -> str:
        return (f"{self.nombre}: {self.potencia_watts} W, {self.horas_por_dia} h/d, "
                f"{self.dias_por_mes} días, consumo={self.consumo_kwh():.2f} kWh, "
                f"costo={self.costo_mensual():.2f}")


@dataclass
class RegistroAparatos:
    aparatos: List[Aparato] = field(default_factory=list)

    def agregar(self, aparato: Aparato) -> None:
        self.aparatos.append(aparato)

    def consumo_total_kwh(self) -> float:
        return sum(a.consumo_kwh() for a in self.aparatos)

    def costo_total(self) -> float:
        return sum(a.costo_mensual() for a in self.aparatos)

    def ordenar_por_consumo(self, reverse: bool = True) -> None:
        """Ordena la lista in-place por consumo mensual (mayor a menor por defecto)."""
        self.aparatos.sort(key=lambda a: a.consumo_kwh(), reverse=reverse)

    def generar_resumen(self) -> str:
        lines = [a.resumen() for a in self.aparatos]
        lines.append(f"\nConsumo total: {self.consumo_total_kwh():.2f} kWh")
        lines.append(f"Gasto total: {self.costo_total():.2f}")
        return "\n".join(lines)
