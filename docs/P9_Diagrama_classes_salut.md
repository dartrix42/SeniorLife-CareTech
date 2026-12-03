# Pregunta 9. Diagrama de classes del domini: salut

![Diagrama de classes: salut](../img/P9_classes_salut.png)

## Canvis en classes reutilitzades

- `Usuari`: s'hi afegeix `codiHistoriaClinica`. L'alerta d'urgències l'obté de l'usuari monitoritzat, per evitar duplicar-lo.
- `Persona` i `PersonalSanitari`: sense canvis.

## Claus

| Classe | Clau |
|---|---|
| ConstantVital | nom |
| DispositiuIoT | numSerie |
| Monitoratge | (Usuari, ConstantVital) |
| Mesura | (DispositiuIoT, Monitoratge, dataHora) |
| ValorMesura | (Mesura, nom) |
| Llindar | (Monitoratge, nom) |
| Alerta | (Llindar, subclasse, telefonContacte) |

## Restriccions d'integritat textuals

1. `Llindar.nivellMinim` ≤ `Llindar.nivellMaxim`.
2. Tota `AlertaUrgencies` té `nivellRisc = Alt`.
3. Els usuaris amb una `AlertaUrgencies` configurada han de tenir `codiHistoriaClinica`.
4. `fiValidesa` = `iniciValidesa` + 24 hores.
5. La constant vital d'una mesura ha de ser una de les que pot monitoritzar el dispositiu que la pren.
6. El dispositiu d'una mesura ha de pertànyer a l'usuari del monitoratge corresponent.
7. Una mesura només activa una alerta si és del mateix monitoratge que el llindar i algun valor en surt dels límits.
8. Les unitats dels valors i del llindar comparats han de ser compatibles.
9. La generalització d'`Alerta` és {disjoint, complete}.

## Supòsits

- Els llindars es configuren per a cada usuari i constant vital.
- `AlertaMedica` representa una alerta configurada. La clau i les dates de validesa corresponen a la seva darrera activació.
