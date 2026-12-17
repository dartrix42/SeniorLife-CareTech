# Pregunta 11 [OPCIONAL]. Primera versió del codi

## Abast

Es lliura un **mòdul de backend (Model i Controlador)** en Python amb la funcionalitat gairebé completa de dos casos d'ús:

- **CU01. Completar el registre mèdic**: consentiment, formulari, cita, revisió mèdica, configuració d'alertes i alta. Inclou els alternatius 3a, 6a, 8a, 9b i 11a.
- **CU11. Atendre una alerta de salut**: recepció de la mesura, comparació amb els llindars, creació i enviament d'alertes, obertura i tancament.

La vista web no s'ha implementat: només es defineix el seu contracte (`Vista`) i s'hi inclouen una vista de consola i una en memòria per als tests. Es prova a nivell lògic amb **21 tests unitaris i d'integració** (`pytest`), que passen tots.

## Estructura

```
src/seniorlife/
├── interfaces.py     # contractes (ABC)
├── errors.py         # excepcions del domini
├── model.py          # PerfilMedic, Llindar, Mesura, Medicacio, Contacte
├── alertes.py        # Alerta, AlertaUrgencies, AlertaMedica, AlertaCuidador
├── factories.py      # AlertaFactory
├── auditoria.py      # RegistreAuditoria (Singleton)
├── repositoris.py    # implementacions en memòria dels contractes
└── controladors.py   # ControladorRegistre (CU01) i ControladorMonitoratge (CU11)
tests/test_seniorlife.py
```

## Contractes (interfícies)

| Interfície | Mètodes | Implementació inclosa | Substituïble per |
|---|---|---|---|
| `RepositoriPerfils` | `desar(perfil)`, `obtenir(id_usuari)` | `RepositoriPerfilsMemoria` | MySQL, PostgreSQL |
| `RepositoriAlertes` | `desar`, `obtenir`, `obertes` | `RepositoriAlertesMemoria` | MySQL, PostgreSQL |
| `ServeiAgenda` | `dates_disponibles()`, `reservar(data, id_usuari)` | `AgendaMemoria` | Calendari extern |
| `ServeiNotificacions` | `enviar(telefon, missatge)` | `NotificacionsMemoria` | SMS, trucada automàtica |
| `Vista` | `mostrar(missatge)` | `VistaConsola`, `VistaMemoria` | Web o app mòbil |
| `Rellotge` | `ara()` | `RellotgeSistema`, `RellotgeFix` | — |

Els controladors només depenen d'aquestes interfícies (inversió de dependències), de manera que canviar la persistència no afecta la lògica.

## Patrons de disseny

| Patró | On | Per què |
|---|---|---|
| **MVC** | `model.py` / `controladors.py` / `Vista` | Separa la lògica, l'orquestració i la presentació, tal com als diagrames de seqüència (P7). |
| **Factory** | `AlertaFactory` | Centralitza la creació dels tres tipus d'alerta i imposa les restriccions d'integritat (urgències sempre risc alt, clau de 24 h, telèfon obligatori). |
| **Singleton** | `RegistreAuditoria` | Un únic registre d'auditoria per complir el RGPD, amb inicialització segura entre fils. |
| **Repository** | `RepositoriPerfils`, `RepositoriAlertes` | Aïlla la persistència del domini. |
| **Injecció de dependències** | Constructors dels controladors | Permet substituir serveis i fer proves amb dobles en memòria. |

## Qualitat i restriccions implementades

- Màquina d'estats del perfil (`ESBORRANY → PENDENT_CITA → CITA_CONFIRMADA → VALIDAT → ACTIU`), amb `ErrorEstat` davant transicions il·legals.
- Sense consentiment no es pot omplir el formulari ni monitoritzar (RGPD).
- `Llindar.minim ≤ maxim` i unitats compatibles amb la mesura (restriccions de P9).
- `AlertaMedica.fi_validesa` és derivat (`inici_validesa` + 24 h).
- Codi amb tipus, excepcions pròpies i cap dependència externa (només la llibreria estàndard).

## Com executar-ho

```bash
pip install pytest
python -m pytest -q tests
```

## Límits d'aquesta versió

- La persistència és en memòria. Els contractes estan preparats per a una base de dades.
- No hi ha vista web real ni integració amb dispositius IoT o serveis d'SMS reals.
- Els avisos a emergències són simulats a través de `ServeiNotificacions`.
