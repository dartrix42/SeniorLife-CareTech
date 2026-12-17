# Pregunta 5. Diagrames de casos d'ús i descripcions (DCUS)

## CU01. Completar el registre mèdic

![Diagrama de casos d'ús CU01](../img/CU01_casos_us.png)

| Camp | Descripció |
|---|---|
| Identificador | CU01. Completar el registre mèdic |
| Actor principal | Persona gran |
| Actors de suport | Familiar, personal mèdic |
| Nivell | Usuari |
| Àmbit | Sistema SeniorLife |

**Escenari principal d'èxit**
1. La persona gran sol·licita activar la secció mèdica.
2. El sistema informa sobre el tractament de les dades i demana el consentiment explícit.
3. La persona gran dona el consentiment.
4. La persona gran omple el formulari mèdic.
5. La persona gran introdueix la medicació actual.
6. El sistema valida els camps obligatoris i mostra les dates disponibles.
7. La persona gran tria una data i el sistema confirma la cita.
8. En la data acordada, la persona gran i el personal mèdic fan la videoconferència.
9. El personal mèdic revisa i valida el formulari i la medicació.
10. El personal mèdic configura els paràmetres, els llindars i les persones a avisar.
11. El personal mèdic revisa el resum del perfil i el valida.
12. El sistema dona d'alta el perfil mèdic, activa les alertes i ho notifica a la persona gran.

**Escenaris alternatius**
- **3a.** No dona el consentiment: el sistema no activa la secció mèdica i el cas d'ús acaba. Les funcions socials continuen disponibles.
- **4a.** Un familiar omple el formulari i la medicació (passos 4 i 5) en nom de la persona gran.
- **6a.** Falten camps obligatoris: el sistema els indica i torna al pas 4.
- **7a.** Cap data va bé: el sistema desa l'esborrany i avisa quan hi hagi noves dates.
- **8a.** La videoconferència falla o no s'hi assisteix: es torna al pas 7.
- **9a.** Falta informació: el personal mèdic fa preguntes, introdueix les dades i continua.
- **9b.** Cal canviar la posologia: el personal mèdic la modifica, valida les alertes de medicació i continua.
- **11a.** Calen més proves o informació: el perfil queda pendent i es demana una nova cita (pas 7).

## CU02. Fer una videoconferència

![Diagrama de casos d'ús CU02](../img/CU02_casos_us.png)

| Camp | Descripció |
|---|---|
| Identificador | CU02. Fer una videoconferència |
| Actor principal | Persona gran |
| Actors de suport | Contacte (familiar, amic o voluntari), servei de videoconferència |
| Nivell | Usuari |
| Àmbit | Sistema SeniorLife |

**Escenari principal d'èxit**
1. La persona gran obre la llista de contactes.
2. El sistema mostra els contactes amb fotografia i disponibilitat.
3. La persona gran selecciona un contacte.
4. El sistema envia la sol·licitud de trucada.
5. El contacte accepta.
6. El sistema estableix la videoconferència.
7. La persona gran finalitza la trucada.
8. El sistema tanca la connexió i registra la durada.

**Escenaris alternatius**
- **5a.** El contacte no respon o rebutja: el sistema ofereix enviar un missatge de veu (CU03).
- **6a.** La connexió és deficient: el sistema ofereix continuar només amb àudio.

## CU05. Gestionar el consentiment de monitoratge

![Diagrama de casos d'ús CU05](../img/CU05_casos_us.png)

| Camp | Descripció |
|---|---|
| Identificador | CU05. Gestionar el consentiment de monitoratge |
| Actor principal | Persona gran |
| Actors de suport | Personal mèdic, familiar |
| Nivell | Usuari |
| Àmbit | Sistema SeniorLife |

**Escenari principal d'èxit**
1. La persona gran accedeix a l'apartat de privacitat.
2. El sistema mostra qui la monitoritza, quan i quins paràmetres.
3. La persona gran activa o desactiva un seguiment.
4. El sistema explica les conseqüències i demana confirmació.
5. La persona gran confirma.
6. El sistema aplica el canvi, el registra i el notifica als afectats.

**Escenaris alternatius**
- **5a.** La persona gran cancel·la: es manté la configuració anterior.
- **6a.** No es pot enviar la notificació: el canvi s'aplica i l'enviament es reintenta.

## CU11. Atendre una alerta de salut

![Diagrama de casos d'ús CU11](../img/CU11_casos_us.png)

| Camp | Descripció |
|---|---|
| Identificador | CU11. Atendre una alerta de salut |
| Actor principal | Personal mèdic |
| Actors de suport | Dispositiu wearable, familiar, serveis d'emergència |
| Nivell | Usuari |
| Àmbit | Sistema SeniorLife |

**Escenari principal d'èxit**
1. El wearable envia una mesura.
2. El sistema detecta que surt del llindar configurat.
3. El sistema crea les alertes corresponents al llindar superat (l'alerta al personal mèdic inclou una clau d'accés temporal de 24 h) i avisa el personal mèdic i els familiars.
4. El personal mèdic obre l'alerta.
5. El sistema mostra la mesura i les dades autoritzades.
6. El personal mèdic contacta amb la persona gran i valora la situació.
7. El personal mèdic registra l'actuació i tanca l'activació de l'alerta.

**Escenaris alternatius**
- **3a.** L'alerta és crítica: el sistema avisa també directament els serveis d'emergència.
- **4a.** El personal mèdic no respon en el temps establert: el sistema reenvia l'avís a un altre professional.
- **6a.** La persona gran no respon: el personal mèdic contacta amb el cuidador o amb emergències.
