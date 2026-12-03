# Pregunta 3

## 3a. Requisits en conflicte

### Conflicte 1: ingressos per publicitat i aplicació sense anuncis

| Requisit | Stakeholder |
|---|---|
| R-A. Consultar estadístiques d'interacció amb els anuncis (implica mostrar publicitat) | Eduardo (CFO) |
| R-B. L'aplicació no ha de contenir publicitat | Antonio (familiar) |

**Raonament:** no es poden satisfer tots dos alhora per al mateix usuari. A més, els anuncis poden distreure la persona gran i perjudicar l'objectiu d'executar accions en menys de 10 segons.

**Possible resolució:** no mostrar mai anuncis a les persones grans i oferir als familiars una subscripció sense publicitat. Cal negociar-ho amb els stakeholders.

### Conflicte 2: plataformes limitades i ús en qualsevol dispositiu

| Requisit | Stakeholder |
|---|---|
| R-C. Aplicació de tauleta Android per a la gent gran i aplicació mòbil iOS/Android per a la resta | Alejandra (CTO) |
| R-D. Poder utilitzar l'aplicació en qualsevol dispositiu (mòbil, PC, Mac o tauleta) sense comprar aparells | Antonio (familiar) |

**Raonament:** la proposta d'Alejandra exclou PC i Mac i obliga la persona gran a tenir una tauleta Android. Donar suport a tot augmenta el cost i el termini d'un MVP finançat amb una subvenció.

**Possible resolució:** fer l'MVP amb les plataformes d'Alejandra i planificar una versió web posterior.

## 3b. Requisits dependents

**Cas d'ús: Completar el registre mèdic i activar el monitoratge**

- **RD1.** La persona gran dona consentiment explícit per al seguiment.
- **RD2.** La persona gran o un familiar omple el formulari mèdic i la medicació.
- **RD3.** El personal mèdic valida el perfil mèdic.
- **RD4.** El personal mèdic configura els paràmetres, els llindars i els contactes d'avís.
- **RD5.** El sistema genera alarmes quan un paràmetre surt del llindar.
- **RD6.** El sistema avisa els serveis d'emergència si l'alarma és crítica.

**Raonament:**
- **Implicació:** RD5 requereix RD4, ja que sense llindars no es pot detectar cap anomalia. RD4 requereix RD3, i RD3 requereix RD2. Tot el seguiment requereix RD1.
- **Subconjunt:** RD6 és un cas particular de RD5, perquè només s'aplica al subconjunt d'alarmes crítiques.
