# Pregunta 8. Diagrama de classes del domini: xarxa social

![Diagrama de classes: xarxa social](../img/P8_classes_social.png)

## Claus

| Classe | Clau |
|---|---|
| Usuari | identificador |
| XarxaSocial | numId |
| Persona (i subclasses) | dni |
| CentreSanitari | nom |
| Medicament | nom |
| Visita | (Usuari, PersonalSanitari, data) |
| Prescripcio | (Visita, Medicament) |

## Restriccions d'integritat textuals

1. `Usuari.identificador` està format per lletres i dígits.
2. Tot `PersonalSanitari` té almenys un telèfon de contacte.
3. `XarxaSocial.nombrePersones` és igual al nombre de persones associades a la xarxa. És una dada derivable que s'emmagatzema a petició del client.
4. La generalització de `Persona` és {disjoint, complete}. La de `PersonalSanitari` també.
5. En una `Data`, el dia ha de ser vàlid per al mes i l'any.
6. La data d'una visita no pot ser anterior a la data de registre de l'usuari.

## Supòsits

- `Usuari` (compte de SeniorLife) i `Persona` (contacte d'una xarxa) es modelen per separat, ja que l'enunciat els identifica de manera diferent.
- Cada persona té un únic rol. El grau de parentiu s'interpreta respecte d'un sol usuari.
- "Tipus de visita" s'interpreta com la modalitat presencial o virtual.
- Del medicament només es modela el nom.
