"""Jerarquia d'alertes (Alerta, AlertaUrgencies, AlertaMedica, AlertaCuidador)."""
from abc import ABC
from datetime import datetime, timedelta
from typing import Optional

from .errors import ErrorEstat, ErrorValidacio
from .model import Llindar, Mesura, Risc

VALIDESA_CLAU = timedelta(hours=24)


class Alerta(ABC):
    def __init__(self, id_alerta: str, id_usuari: str, risc: Risc, telefon_contacte: str,
                 mesura: Mesura, llindar: Llindar):
        if not telefon_contacte:
            raise ErrorValidacio("Tota alerta necessita un telèfon de contacte")
        self.id = id_alerta
        self.id_usuari = id_usuari
        self.risc = risc
        self.telefon_contacte = telefon_contacte
        self.mesura = mesura
        self.llindar = llindar
        self.oberta = True
        self.actuacio: Optional[str] = None

    def missatge(self) -> str:
        raise NotImplementedError

    def tancar(self, actuacio: str) -> None:
        if not self.oberta:
            raise ErrorEstat("L'alerta ja està tancada")
        if not actuacio:
            raise ErrorValidacio("Cal descriure l'actuació")
        self.actuacio = actuacio
        self.oberta = False


class AlertaUrgencies(Alerta):
    def __init__(self, *args, necessita_ambulancia: bool, codi_historia_clinica: str, **kw):
        super().__init__(*args, **kw)
        if self.risc is not Risc.ALT:
            raise ErrorValidacio("Una alerta als serveis d'emergència sempre és de nivell alt")
        self.necessita_ambulancia = necessita_ambulancia
        self.codi_historia_clinica = codi_historia_clinica

    def missatge(self) -> str:
        amb = "SÍ" if self.necessita_ambulancia else "NO"
        return (f"URGÈNCIA usuari {self.id_usuari}: {self.mesura.constant}="
                f"{self.mesura.valor}{self.mesura.unitats}. Ambulància: {amb}. "
                f"Història clínica: {self.codi_historia_clinica}")


class AlertaMedica(Alerta):
    def __init__(self, *args, clau_acces: str, inici_validesa: datetime, descripcio: str, **kw):
        super().__init__(*args, **kw)
        self.clau_acces = clau_acces
        self.inici_validesa = inici_validesa
        self.descripcio = descripcio

    @property
    def fi_validesa(self) -> datetime:  # atribut derivat: inici + 24 h
        return self.inici_validesa + VALIDESA_CLAU

    def clau_vigent(self, ara: datetime) -> bool:
        return self.inici_validesa <= ara < self.fi_validesa

    def missatge(self) -> str:
        return f"{self.descripcio} Clau d'accés (24 h): {self.clau_acces}"


class AlertaCuidador(Alerta):
    def __init__(self, *args, instruccions: str, **kw):
        super().__init__(*args, **kw)
        self.instruccions = instruccions

    def missatge(self) -> str:
        return self.instruccions
