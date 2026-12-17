"""Controladors (C d'MVC): orquestren els casos d'ús CU01 i CU11.

Només parlen amb les interfícies (contractes), mai amb implementacions concretes.
"""
from datetime import datetime

from .auditoria import RegistreAuditoria
from .errors import ErrorConsentiment, ErrorValidacio
from .factories import AlertaFactory
from .interfaces import (RepositoriAlertes, RepositoriPerfils, ServeiAgenda, ServeiNotificacions,
                         Vista)
from .model import EstatPerfil, Mesura, PerfilMedic, Risc


class ControladorRegistre:
    """CU01. Completar el registre mèdic."""

    def __init__(self, perfils: RepositoriPerfils, agenda: ServeiAgenda,
                 notificacions: ServeiNotificacions, vista: Vista):
        self._perfils, self._agenda = perfils, agenda
        self._notificacions, self._vista = notificacions, vista
        self._auditoria = RegistreAuditoria()

    def iniciar_registre(self, id_usuari: str, codi_historia_clinica: str = None) -> PerfilMedic:
        perfil = PerfilMedic(id_usuari, codi_historia_clinica)
        self._perfils.desar(perfil)
        self._vista.mostrar("Les teves dades mèdiques es tractaran amb el teu consentiment explícit. Acceptes?")
        return perfil

    def registrar_consentiment(self, id_usuari: str, donat: bool) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.registrar_consentiment(donat)
        self._perfils.desar(perfil)
        self._auditoria.registrar(id_usuari, f"consentiment={donat}")
        if not donat:
            self._vista.mostrar("Secció mèdica no activada. Les funcions socials continuen disponibles.")

    def omplir_formulari(self, id_usuari: str, dades: dict, medicacio: list) -> list:
        perfil = self._perfils.obtenir(id_usuari)
        faltants = perfil.omplir_formulari(dades, medicacio)
        self._perfils.desar(perfil)
        if faltants:
            self._vista.mostrar("Falten camps obligatoris: " + ", ".join(faltants))
        return faltants

    def dates_disponibles(self) -> list:
        return self._agenda.dates_disponibles()

    def triar_data(self, id_usuari: str, data: datetime) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        self._agenda.reservar(data, id_usuari)
        perfil.confirmar_cita(data)
        self._perfils.desar(perfil)
        self._vista.mostrar(f"Cita confirmada: {data:%d/%m/%Y %H:%M}")

    def videoconferencia_fallida(self, id_usuari: str) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.cita_fallida()
        self._perfils.desar(perfil)
        self._vista.mostrar("La videoconferència no s'ha pogut fer. Tria una nova data.")

    def modificar_posologia(self, id_usuari: str, medicament: str, posologia: str) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.modificar_posologia(medicament, posologia)
        self._perfils.desar(perfil)
        self._auditoria.registrar(id_usuari, f"posologia {medicament} -> {posologia}")

    def configurar_alertes(self, id_usuari: str, llindars: list, contactes: list) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.configurar_alertes(llindars, contactes)
        self._perfils.desar(perfil)

    def demanar_mes_proves(self, id_usuari: str) -> None:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.demanar_mes_proves()
        self._perfils.desar(perfil)
        self._vista.mostrar("Perfil pendent: calen més proves. Cal una nova cita.")

    def validar_i_donar_alta(self, id_usuari: str, telefon_persona: str) -> PerfilMedic:
        perfil = self._perfils.obtenir(id_usuari)
        perfil.validar()
        perfil.activar()
        self._perfils.desar(perfil)
        self._auditoria.registrar(id_usuari, "perfil mèdic actiu")
        self._notificacions.enviar(telefon_persona, "El teu perfil mèdic ja està actiu.")
        self._vista.mostrar("Perfil mèdic donat d'alta amb les alertes de monitoratge actives.")
        return perfil


class ControladorMonitoratge:
    """CU11. Atendre una alerta de salut."""

    def __init__(self, perfils: RepositoriPerfils, alertes: RepositoriAlertes,
                 factory: AlertaFactory, notificacions: ServeiNotificacions, vista: Vista):
        self._perfils, self._alertes = perfils, alertes
        self._factory, self._notificacions, self._vista = factory, notificacions, vista
        self._auditoria = RegistreAuditoria()

    def rebre_mesura(self, id_usuari: str, mesura: Mesura) -> list:
        perfil = self._perfils.obtenir(id_usuari)
        if perfil.estat is not EstatPerfil.ACTIU or not perfil.consentiment:
            raise ErrorConsentiment("Monitoratge no autoritzat per a aquest usuari")
        creades = []
        for llindar in perfil.llindars:
            if not llindar.surt(mesura):
                continue
            for contacte in perfil.contactes:
                tipus = "medica" if contacte.rol == "metge" else "cuidador"
                creades.append(self._factory.crear(
                    tipus, id_usuari=id_usuari, mesura=mesura, llindar=llindar,
                    telefon=contacte.telefon))
            if llindar.risc is Risc.ALT:
                telefon_112 = "112"
                creades.append(self._factory.crear(
                    "urgencies", id_usuari=id_usuari, mesura=mesura, llindar=llindar,
                    telefon=telefon_112, codi_historia_clinica=perfil.codi_historia_clinica,
                    necessita_ambulancia=True))
        for alerta in creades:
            self._alertes.desar(alerta)
            self._notificacions.enviar(alerta.telefon_contacte, alerta.missatge())
            self._auditoria.registrar(id_usuari, f"alerta {alerta.id}")
        return creades

    def obrir_alerta(self, id_alerta: str):
        alerta = self._alertes.obtenir(id_alerta)
        self._vista.mostrar(alerta.missatge())
        return alerta

    def tancar_alerta(self, id_alerta: str, actuacio: str) -> None:
        alerta = self._alertes.obtenir(id_alerta)
        alerta.tancar(actuacio)
        self._alertes.desar(alerta)
        self._auditoria.registrar(alerta.id_usuari, f"alerta {id_alerta} tancada")
