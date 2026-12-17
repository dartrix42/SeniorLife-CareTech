"""Contractes (interfícies) que desacoblen el nucli del domini de la infraestructura.

Qualsevol implementació (MySQL, PostgreSQL, un servei SMS real...) només ha de
complir aquests contractes. Principi d'inversió de dependències (DIP).
"""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional


class RepositoriPerfils(ABC):
    @abstractmethod
    def desar(self, perfil) -> None:
        """Desa o actualitza un perfil mèdic."""

    @abstractmethod
    def obtenir(self, id_usuari: str):
        """Retorna el perfil de l'usuari o llança NoTrobat."""


class RepositoriAlertes(ABC):
    @abstractmethod
    def desar(self, alerta) -> None: ...

    @abstractmethod
    def obtenir(self, id_alerta: str): ...

    @abstractmethod
    def obertes(self) -> list: ...


class ServeiAgenda(ABC):
    @abstractmethod
    def dates_disponibles(self) -> list[datetime]:
        """Dates lliures per a la videoconferència."""

    @abstractmethod
    def reservar(self, data: datetime, id_usuari: str) -> None:
        """Reserva una data. Llança ErrorValidacio si ja no està disponible."""


class ServeiNotificacions(ABC):
    @abstractmethod
    def enviar(self, telefon: str, missatge: str) -> None:
        """Envia un avís (SMS, trucada automàtica, push...)."""


class Vista(ABC):
    """Capa de presentació (V d'MVC). Pot ser web, mòbil o consola."""

    @abstractmethod
    def mostrar(self, missatge: str) -> None: ...


class Rellotge(ABC):
    @abstractmethod
    def ara(self) -> datetime: ...
