"""Patró Singleton: un únic registre d'auditoria per a tota l'aplicació (RGPD)."""
import threading
from datetime import datetime


class RegistreAuditoria:
    _instancia = None
    _pany = threading.Lock()

    def __new__(cls):
        if cls._instancia is None:
            with cls._pany:
                if cls._instancia is None:  # double-checked locking
                    inst = super().__new__(cls)
                    inst._entrades = []
                    cls._instancia = inst
        return cls._instancia

    def registrar(self, usuari: str, accio: str) -> None:
        self._entrades.append((datetime.now(), usuari, accio))

    def entrades(self) -> list:
        return list(self._entrades)

    def buidar(self) -> None:
        self._entrades.clear()
