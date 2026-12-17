"""Model (M d'MVC): entitats del domini i les seves regles."""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from .errors import ErrorConsentiment, ErrorEstat, ErrorValidacio


class Risc(Enum):
    BAIX = 1
    MITJA = 2
    ALT = 3


class EstatPerfil(Enum):
    ESBORRANY = "esborrany"
    SENSE_CONSENTIMENT = "sense_consentiment"
    PENDENT_CITA = "pendent_cita"
    CITA_CONFIRMADA = "cita_confirmada"
    PENDENT_PROVES = "pendent_proves"
    VALIDAT = "validat"
    ACTIU = "actiu"


CAMPS_OBLIGATORIS = ("nom", "data_naixement", "telefon", "contacte_emergencia")


@dataclass(frozen=True)
class Medicacio:
    nom: str
    posologia: str


@dataclass(frozen=True)
class Llindar:
    nom: str
    constant: str
    minim: float
    maxim: float
    unitats: str
    risc: Risc = Risc.MITJA

    def __post_init__(self):
        if self.minim > self.maxim:
            raise ErrorValidacio("El nivell mínim no pot superar el màxim")

    def surt(self, mesura: "Mesura") -> bool:
        if mesura.constant != self.constant:
            return False
        if mesura.unitats != self.unitats:
            raise ErrorValidacio("Unitats incompatibles entre mesura i llindar")
        return not (self.minim <= mesura.valor <= self.maxim)


@dataclass(frozen=True)
class Mesura:
    dispositiu: str
    constant: str
    valor: float
    unitats: str
    data_hora: datetime


@dataclass
class Contacte:
    nom: str
    telefon: str
    rol: str  # "cuidador" | "metge"


@dataclass
class PerfilMedic:
    id_usuari: str
    codi_historia_clinica: Optional[str] = None
    estat: EstatPerfil = EstatPerfil.ESBORRANY
    consentiment: bool = False
    dades: dict = field(default_factory=dict)
    medicacio: list = field(default_factory=list)
    cita: Optional[datetime] = None
    llindars: list = field(default_factory=list)
    contactes: list = field(default_factory=list)

    # --- consentiment ---
    def registrar_consentiment(self, donat: bool) -> None:
        self.consentiment = donat
        self.estat = EstatPerfil.ESBORRANY if donat else EstatPerfil.SENSE_CONSENTIMENT

    def _exigir(self, *estats: EstatPerfil) -> None:
        if self.estat not in estats:
            raise ErrorEstat(f"Operació no permesa en l'estat {self.estat.value}")

    # --- formulari ---
    def camps_faltants(self) -> list:
        return [c for c in CAMPS_OBLIGATORIS if not self.dades.get(c)]

    def omplir_formulari(self, dades: dict, medicacio: list) -> list:
        if not self.consentiment:
            raise ErrorConsentiment("Cal el consentiment explícit abans d'omplir el formulari")
        self._exigir(EstatPerfil.ESBORRANY)
        self.dades.update(dades)
        self.medicacio = list(medicacio)
        faltants = self.camps_faltants()
        if not faltants:
            self.estat = EstatPerfil.PENDENT_CITA
        return faltants

    # --- cita ---
    def confirmar_cita(self, data: datetime) -> None:
        self._exigir(EstatPerfil.PENDENT_CITA, EstatPerfil.PENDENT_PROVES)
        self.cita = data
        self.estat = EstatPerfil.CITA_CONFIRMADA

    def cita_fallida(self) -> None:
        """La videoconferència falla o no s'hi assisteix (alternatiu 8a)."""
        self._exigir(EstatPerfil.CITA_CONFIRMADA)
        self.cita = None
        self.estat = EstatPerfil.PENDENT_CITA

    # --- revisió mèdica ---
    def modificar_posologia(self, medicament: str, posologia: str) -> None:
        self._exigir(EstatPerfil.CITA_CONFIRMADA)
        if not any(m.nom == medicament for m in self.medicacio):
            raise ErrorValidacio(f"Medicament desconegut: {medicament}")
        self.medicacio = [
            Medicacio(m.nom, posologia) if m.nom == medicament else m for m in self.medicacio
        ]

    def configurar_alertes(self, llindars: list, contactes: list) -> None:
        self._exigir(EstatPerfil.CITA_CONFIRMADA)
        if not llindars:
            raise ErrorValidacio("Cal almenys un llindar")
        self.llindars = list(llindars)
        self.contactes = list(contactes)

    def demanar_mes_proves(self) -> None:
        self._exigir(EstatPerfil.CITA_CONFIRMADA)
        self.cita = None
        self.estat = EstatPerfil.PENDENT_PROVES

    def validar(self) -> None:
        self._exigir(EstatPerfil.CITA_CONFIRMADA)
        if not self.llindars:
            raise ErrorValidacio("No es pot validar sense alertes configurades")
        self.estat = EstatPerfil.VALIDAT

    def activar(self) -> None:
        self._exigir(EstatPerfil.VALIDAT)
        self.estat = EstatPerfil.ACTIU
