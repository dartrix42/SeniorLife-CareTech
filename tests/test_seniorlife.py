import sys
from datetime import datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from seniorlife.alertes import AlertaCuidador, AlertaMedica, AlertaUrgencies  # noqa: E402
from seniorlife.auditoria import RegistreAuditoria  # noqa: E402
from seniorlife.controladors import ControladorMonitoratge, ControladorRegistre  # noqa: E402
from seniorlife.errors import ErrorConsentiment, ErrorEstat, ErrorValidacio, NoTrobat  # noqa: E402
from seniorlife.factories import AlertaFactory  # noqa: E402
from seniorlife.model import Contacte, EstatPerfil, Llindar, Medicacio, Mesura, Risc  # noqa: E402
from seniorlife.repositoris import (AgendaMemoria, NotificacionsMemoria, RellotgeFix,  # noqa: E402
                                    RepositoriAlertesMemoria, RepositoriPerfilsMemoria, VistaMemoria)

AVUI = datetime(2026, 12, 18, 10, 0)
DADES = {"nom": "Rosa", "data_naixement": "1944-03-02", "telefon": "600111222",
         "contacte_emergencia": "Anna"}
MEDS = [Medicacio("Enalapril", "1 cada 12 h")]
LLINDARS = [Llindar("Pols alt", "pols", 50, 110, "bpm", Risc.MITJA),
            Llindar("Pols crític", "pols", 30, 150, "bpm", Risc.ALT)]
CONTACTES = [Contacte("Dra. Soler", "611000111", "metge"), Contacte("Anna", "622000222", "cuidador")]


@pytest.fixture
def entorn():
    RegistreAuditoria().buidar()
    perfils, alertes = RepositoriPerfilsMemoria(), RepositoriAlertesMemoria()
    agenda = AgendaMemoria([AVUI + timedelta(days=2), AVUI + timedelta(days=3)])
    notif, vista = NotificacionsMemoria(), VistaMemoria()
    factory = AlertaFactory(RellotgeFix(AVUI))
    reg = ControladorRegistre(perfils, agenda, notif, vista)
    mon = ControladorMonitoratge(perfils, alertes, factory, notif, vista)
    return reg, mon, perfils, alertes, agenda, notif, vista


def registre_actiu(reg):
    reg.iniciar_registre("u1", "HC-001")
    reg.registrar_consentiment("u1", True)
    reg.omplir_formulari("u1", DADES, MEDS)
    reg.triar_data("u1", reg.dates_disponibles()[0])
    reg.configurar_alertes("u1", LLINDARS, CONTACTES)
    return reg.validar_i_donar_alta("u1", "600111222")


# ---------- CU01 ----------
def test_cu01_escenari_principal(entorn):
    reg, _, perfils, _, _, notif, _ = entorn
    perfil = registre_actiu(reg)
    assert perfil.estat is EstatPerfil.ACTIU
    assert notif.enviats[-1] == ("600111222", "El teu perfil mèdic ja està actiu.")
    assert perfils.obtenir("u1").llindars == LLINDARS


def test_cu01_3a_sense_consentiment(entorn):
    reg, *_, vista = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", False)
    with pytest.raises(ErrorConsentiment):
        reg.omplir_formulari("u1", DADES, MEDS)
    assert "no activada" in vista.missatges[-1]


def test_cu01_6a_camps_faltants(entorn):
    reg, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    assert reg.omplir_formulari("u1", {"nom": "Rosa"}, MEDS) == [
        "data_naixement", "telefon", "contacte_emergencia"]
    assert reg.omplir_formulari("u1", DADES, MEDS) == []


def test_cu01_8a_videoconferencia_fallida_torna_a_triar(entorn):
    reg, _, perfils, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    reg.omplir_formulari("u1", DADES, MEDS)
    reg.triar_data("u1", reg.dates_disponibles()[0])
    reg.videoconferencia_fallida("u1")
    assert perfils.obtenir("u1").estat is EstatPerfil.PENDENT_CITA


def test_cu01_9b_modificar_posologia(entorn):
    reg, _, perfils, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    reg.omplir_formulari("u1", DADES, MEDS)
    reg.triar_data("u1", reg.dates_disponibles()[0])
    reg.modificar_posologia("u1", "Enalapril", "1 cada 24 h")
    assert perfils.obtenir("u1").medicacio[0].posologia == "1 cada 24 h"


def test_cu01_11a_mes_proves(entorn):
    reg, _, perfils, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    reg.omplir_formulari("u1", DADES, MEDS)
    reg.triar_data("u1", reg.dates_disponibles()[0])
    reg.demanar_mes_proves("u1")
    assert perfils.obtenir("u1").estat is EstatPerfil.PENDENT_PROVES


def test_no_es_pot_activar_sense_validar(entorn):
    reg, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    with pytest.raises(ErrorEstat):
        reg.validar_i_donar_alta("u1", "600")


def test_data_ja_reservada(entorn):
    reg, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    reg.omplir_formulari("u1", DADES, MEDS)
    data = reg.dates_disponibles()[0]
    reg.triar_data("u1", data)
    reg.videoconferencia_fallida("u1")
    with pytest.raises(ErrorValidacio):
        reg.triar_data("u1", data)


def test_perfil_inexistent(entorn):
    reg, *_ = entorn
    with pytest.raises(NoTrobat):
        reg.registrar_consentiment("zzz", True)


# ---------- CU11 ----------
def mesura(valor, unitats="bpm", constant="pols"):
    return Mesura("DISP-1", constant, valor, unitats, AVUI)


def test_cu11_mesura_normal_no_genera_alertes(entorn):
    reg, mon, _, alertes, *_ = entorn
    registre_actiu(reg)
    assert mon.rebre_mesura("u1", mesura(72)) == []
    assert alertes.obertes() == []


def test_cu11_alerta_mitjana_avisa_metge_i_cuidador(entorn):
    reg, mon, _, alertes, _, notif, _ = entorn
    registre_actiu(reg)
    n0 = len(notif.enviats)
    creades = mon.rebre_mesura("u1", mesura(120))
    assert {type(a) for a in creades} == {AlertaMedica, AlertaCuidador}
    assert len(notif.enviats) - n0 == 2
    assert len(alertes.obertes()) == 2


def test_cu11_3a_alerta_critica_avisa_emergencies(entorn):
    reg, mon, *_ = entorn
    registre_actiu(reg)
    creades = mon.rebre_mesura("u1", mesura(160))
    urg = [a for a in creades if isinstance(a, AlertaUrgencies)]
    assert len(urg) == 1
    assert urg[0].risc is Risc.ALT and urg[0].codi_historia_clinica == "HC-001"
    assert "HC-001" in urg[0].missatge()


def test_cu11_clau_medica_valida_24_hores(entorn):
    reg, mon, *_ = entorn
    registre_actiu(reg)
    med = next(a for a in mon.rebre_mesura("u1", mesura(120)) if isinstance(a, AlertaMedica))
    assert med.fi_validesa == AVUI + timedelta(hours=24)
    assert med.clau_vigent(AVUI + timedelta(hours=23, minutes=59))
    assert not med.clau_vigent(AVUI + timedelta(hours=24))


def test_cu11_tancar_alerta(entorn):
    reg, mon, _, alertes, *_ = entorn
    registre_actiu(reg)
    alerta = mon.rebre_mesura("u1", mesura(120))[0]
    mon.tancar_alerta(alerta.id, "Trucada a la persona; tot correcte")
    assert not alertes.obtenir(alerta.id).oberta
    with pytest.raises(ErrorEstat):
        mon.tancar_alerta(alerta.id, "una altra vegada")


def test_cu11_monitoratge_sense_perfil_actiu(entorn):
    reg, mon, *_ = entorn
    reg.iniciar_registre("u1")
    reg.registrar_consentiment("u1", True)
    with pytest.raises(ErrorConsentiment):
        mon.rebre_mesura("u1", mesura(120))


def test_unitats_incompatibles(entorn):
    reg, mon, *_ = entorn
    registre_actiu(reg)
    with pytest.raises(ErrorValidacio):
        mon.rebre_mesura("u1", mesura(120, unitats="Hz"))


# ---------- Model / Factory / Singleton ----------
def test_llindar_minim_major_que_maxim():
    with pytest.raises(ErrorValidacio):
        Llindar("x", "pols", 100, 50, "bpm")


def test_factory_urgencies_sempre_risc_alt():
    f = AlertaFactory(RellotgeFix(AVUI))
    ll = Llindar("x", "pols", 50, 110, "bpm", Risc.BAIX)
    a = f.crear("urgencies", id_usuari="u", mesura=mesura(200), llindar=ll,
                telefon="112", codi_historia_clinica="HC")
    assert a.risc is Risc.ALT


def test_factory_urgencies_exigeix_historia_clinica():
    f = AlertaFactory(RellotgeFix(AVUI))
    ll = Llindar("x", "pols", 50, 110, "bpm")
    with pytest.raises(ErrorValidacio):
        f.crear("urgencies", id_usuari="u", mesura=mesura(200), llindar=ll, telefon="112")


def test_factory_tipus_desconegut_i_telefon_obligatori():
    f = AlertaFactory(RellotgeFix(AVUI))
    ll = Llindar("x", "pols", 50, 110, "bpm")
    with pytest.raises(ErrorValidacio):
        f.crear("sms", id_usuari="u", mesura=mesura(200), llindar=ll, telefon="1")
    with pytest.raises(ErrorValidacio):
        f.crear("cuidador", id_usuari="u", mesura=mesura(200), llindar=ll, telefon="")


def test_singleton_auditoria():
    assert RegistreAuditoria() is RegistreAuditoria()
    a = RegistreAuditoria()
    a.buidar()
    a.registrar("u", "x")
    assert len(RegistreAuditoria().entrades()) == 1
