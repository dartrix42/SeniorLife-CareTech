# Pregunta 9. Diagrama de classes del domini: salut

![Diagrama de classes: salut](../img/P9_classes_salut.png)

## Canvis en classes reutilitzades

- `Usuari`: s'hi afegeix `codiHistoriaClinica`. L'alerta d'urgències l'obté de l'usuari monitoritzat, per evitar duplicar-lo.
- `Persona` i `PersonalSanitari`: sense canvis.

## Decisió de modelatge: alerta configurada i alerta activada

L'enunciat parla d'alertes en dos sentits:

- **Alerta configurada** (`Alerta` i subclasses): es defineix per a cada llindar i té el tipus, el nivell de risc i el telèfon de contacte.
- **Activació d'una alerta** (`ActivacioAlerta`): es crea cada vegada que una mesura surt d'un llindar. Cada activació queda registrada amb la data i hora i la mesura que l'ha provocada.

La clau d'accés temporal de 24 hores és pròpia de cada activació d'una alerta al personal mèdic (`ClauAccesTemporal`), no de la configuració. Així queda l'historial de qui ha pogut accedir a les dades de l'usuari i quan, d'acord amb el RGPD.

## Claus

| Classe | Clau |
|---|---|
| ConstantVital | nom |
| DispositiuIoT | numSerie |
| Monitoratge | (Usuari, ConstantVital) |
| Mesura | (DispositiuIoT, Monitoratge, dataHora) |
| ValorMesura | (Mesura, nom) |
| Llindar | (Monitoratge, nom) |
| Alerta | (Llindar, telefonContacte) |
| ActivacioAlerta | (Alerta, Mesura) |
| ClauAccesTemporal | clau |

## Restriccions d'integritat textuals

1. `Llindar.nivellMinim` ≤ `Llindar.nivellMaxim`.
2. Tota `AlertaUrgencies` té `nivellRisc = Alt`.
3. Els usuaris amb una `AlertaUrgencies` configurada han de tenir `codiHistoriaClinica`.
4. `ClauAccesTemporal.fiValidesa` = `iniciValidesa` + 24 hores.
5. Una `ClauAccesTemporal` només existeix per a activacions d'una `AlertaMedica`, i tota activació d'una `AlertaMedica` en té exactament una.
6. La constant vital d'una mesura ha de ser una de les que pot monitoritzar el dispositiu que la pren.
7. El dispositiu d'una mesura ha de pertànyer a l'usuari del monitoratge corresponent.
8. Una `ActivacioAlerta` només existeix si la mesura és del mateix monitoratge que el llindar de l'alerta i algun valor de la mesura en surt dels límits.
9. `ActivacioAlerta.dataHora` no pot ser anterior a `Mesura.dataHora`.
10. Les unitats dels valors i del llindar comparats han de ser compatibles.
11. El cuidador d'una `AlertaCuidador` ha de ser un `Familiar` o un `Amic`.
12. La generalització d'`Alerta` és {disjoint, complete}.

## Supòsits

- Els llindars es configuren per a cada usuari i constant vital, ja que els valors normals depenen del pacient.
