"""Implementacions en memòria dels contractes (substituïbles per MySQL/PostgreSQL)."""
from datetime import datetime

from .errors import ErrorValidacio, NoTrobat
from .interfaces import (RepositoriAlertes, RepositoriPerfils, Rellotge, ServeiAgenda,
                         ServeiNotificacions, Vista)


class RepositoriPerfilsMemoria(RepositoriPerfils):
    def __init__(self):
        self._dades = {}

    def desar(self, perfil) -> None:
        self._dades[perfil.id_usuari] = perfil

    def obtenir(self, id_usuari: str):
        try:
            return self._dades[id_usuari]
        except KeyError:
            raise NoTrobat(f"Perfil inexistent: {id_usuari}") from None


class RepositoriAlertesMemoria(RepositoriAlertes):
    def __init__(self):
        self._dades = {}

    def desar(self, alerta) -> None:
        self._dades[alerta.id] = alerta

    def obtenir(self, id_alerta: str):
        try:
            return self._dades[id_alerta]
        except KeyError:
            raise NoTrobat(f"Alerta inexistent: {id_alerta}") from None

    def obertes(self) -> list:
        return [a for a in self._dades.values() if a.oberta]


class AgendaMemoria(ServeiAgenda):
    def __init__(self, dates: list):
        self._lliures = sorted(dates)
        self.reserves = {}

    def dates_disponibles(self) -> list:
        return list(self._lliures)

    def reservar(self, data: datetime, id_usuari: str) -> None:
        if data not in self._lliures:
            raise ErrorValidacio("La data ja no està disponible")
        self._lliures.remove(data)
        self.reserves[id_usuari] = data


class NotificacionsMemoria(ServeiNotificacions):
    def __init__(self):
        self.enviats = []

    def enviar(self, telefon: str, missatge: str) -> None:
        self.enviats.append((telefon, missatge))


class VistaConsola(Vista):
    def mostrar(self, missatge: str) -> None:
        print(missatge)


class VistaMemoria(Vista):
    def __init__(self):
        self.missatges = []

    def mostrar(self, missatge: str) -> None:
        self.missatges.append(missatge)


class RellotgeSistema(Rellotge):
    def ara(self) -> datetime:
        return datetime.now()


class RellotgeFix(Rellotge):
    def __init__(self, instant: datetime):
        self.instant = instant

    def ara(self) -> datetime:
        return self.instant
