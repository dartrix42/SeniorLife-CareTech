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

## Restriccions d'integritat textuals

1. `Usuari.identificador` està format per lletres i dígits.
2. Tot `PersonalSanitari` té almenys un telèfon de contacte.
3. `XarxaSocial.nombrePersones` és igual al nombre de persones associades a la xarxa. És una dada derivable que s'emmagatzema a petició del client.
4. La generalització de `Persona` és {disjoint, complete}. La de `PersonalSanitari` també.
5. En una `Data`, el dia ha de ser vàlid per al mes i l'any.
6. La data d'una visita no pot ser anterior a la data de registre de l'usuari.
7. Un usuari no pot tenir dues visites el mateix dia amb el mateix professional sanitari (conseqüència de la clau de `Visita`).

## Supòsits

- `Usuari` (compte de SeniorLife) i `Persona` (contacte d'una xarxa) es modelen per separat, ja que l'enunciat els identifica de manera diferent.
- Cada persona té un únic rol. El grau de parentiu s'interpreta respecte d'un sol usuari.
- "Tipus de visita" i "presencial o virtual" es modelen com dos atributs diferents (`tipus` i `modalitat`), per cobrir les dues lectures de l'enunciat.
- La prescripció es modela com una associació `prescriu` entre `Visita` i `Medicament`, ja que no té atributs propis.
- Del medicament només es modela el nom.
