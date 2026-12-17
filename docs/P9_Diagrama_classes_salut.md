# Pregunta 9. Diagrama de classes del domini: salut

![Diagrama de classes: salut](../img/P9_classes_salut.png)

## Canvis en classes reutilitzades

- `Usuari`: s'hi afegeix `codiHistoriaClinica`, que necessiten les alertes d'urgències.
- `Persona` i `PersonalSanitari`: sense canvis. Es mostren sense detall.

## Decisió de modelatge

Cada `Alerta` representa una ocurrència: es crea quan una `Mesura` supera un `Llindar`. Per això la clau d'accés temporal de 24 h és un atribut de cada `AlertaMedica`. Cada alerta té la seva pròpia clau i queda l'historial de qui ha pogut accedir a les dades de l'usuari i quan, d'acord amb el RGPD.

L'usuari d'una alerta s'obté navegant pel model: `Alerta` → `Mesura` → `DispositiuIoT` → `Usuari`.

## Claus

| Classe | Clau |
|---|---|
| ConstantVital | nom |
| DispositiuIoT | numSerie |
| Mesura | (DispositiuIoT, ConstantVital, dataHora) |
| ValorMesura | (Mesura, nom) |
| Llindar | (ConstantVital, nom) |
| Alerta | (Mesura, Llindar, telefonContacte) |
| AlertaMedica | clauAccesTemporal (clau alternativa) |

## Restriccions d'integritat textuals

1. `Llindar.nivellMinim` ≤ `Llindar.nivellMaxim`.
2. Tota `AlertaUrgencies` té `nivellRisc = Alt`.
3. `AlertaMedica.fiValidesa` és derivat: `iniciValidesa` + 24 hores.
4. `AlertaMedica.iniciValidesa` no pot ser anterior a la `dataHora` de la mesura que origina l'alerta.
5. La constant vital d'una mesura ha de ser una de les que monitoritza el dispositiu que l'ha presa.
6. El llindar d'una alerta ha de ser de la mateixa constant vital que la mesura que l'origina.
7. Una alerta només existeix si algun valor de la mesura que l'origina queda fora de l'interval [`nivellMinim`, `nivellMaxim`] del llindar, amb unitats compatibles.
8. Si es genera una `AlertaUrgencies`, l'usuari del dispositiu ha de tenir `codiHistoriaClinica`.
9. El cuidador d'una `AlertaCuidador` ha de ser un `Familiar` o un `Amic`.
10. La generalització d'`Alerta` és {disjoint, complete}.

## Supòsits

- Els llindars es defineixen per a cada constant vital, tal com indica l'enunciat, i són comuns a tots els usuaris.
- Un dispositiu pot monitoritzar diverses constants. Cada `Mesura` correspon a una sola constant i pot tenir diversos valors (`ValorMesura`).
