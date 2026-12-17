"""Patró Factory: centralitza la creació d'alertes i garanteix les seves regles d'integritat."""
import itertools
import secrets
from typing import Optional

from .alertes import Alerta, AlertaCuidador, AlertaMedica, AlertaUrgencies
from .errors import ErrorValidacio
from .interfaces import Rellotge
from .model import Llindar, Mesura, Risc


class AlertaFactory:
    TIPUS = ("urgencies", "medica", "cuidador")

    def __init__(self, rellotge: Rellotge):
        self._rellotge = rellotge
        self._seq = itertools.count(1)

    def crear(self, tipus: str, *, id_usuari: str, mesura: Mesura, llindar: Llindar,
              telefon: str, codi_historia_clinica: Optional[str] = None,
              necessita_ambulancia: bool = False) -> Alerta:
        id_alerta = f"AL{next(self._seq):05d}"
        base = (id_alerta, id_usuari, llindar.risc, telefon, mesura, llindar)
        descripcio = (f"Alerta {llindar.nom}: {mesura.constant}={mesura.valor}{mesura.unitats} "
                      f"(rang {llindar.minim}-{llindar.maxim}).")
        if tipus == "urgencies":
            if not codi_historia_clinica:
                raise ErrorValidacio("Falta el codi de la història clínica")
            base = (id_alerta, id_usuari, Risc.ALT, telefon, mesura, llindar)
            return AlertaUrgencies(*base, necessita_ambulancia=necessita_ambulancia,
                                   codi_historia_clinica=codi_historia_clinica)
        if tipus == "medica":
            return AlertaMedica(*base, clau_acces=secrets.token_urlsafe(16),
                                inici_validesa=self._rellotge.ara(), descripcio=descripcio)
        if tipus == "cuidador":
            return AlertaCuidador(*base, instruccions=descripcio + " Contacta amb la persona i valora trucar al 112.")
        raise ErrorValidacio(f"Tipus d'alerta desconegut: {tipus}")
