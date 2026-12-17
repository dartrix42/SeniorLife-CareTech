# Pregunta 10 [OPCIONAL]. Visió visual de l'aplicació

## Idea visual

SeniorLife s'ha de poder fer servir sense ajuda per persones de més de 70 anys (RNF01). Per això el disseny segueix aquests principis:

- **Lletra gran i contrast alt** (blau fosc sobre blanc), d'acord amb WCAG.
- **Una acció per pantalla** i botons grans, amb text clar en lloc d'icones soles.
- **Un codi de colors constant**: blau = navegar, verd = confirmar o trucar, ambre = ajuda, vermell = emergència.
- **Botó SOS sempre visible** a la pantalla d'inici.
- **Formularis curts per passos** amb barra de progrés (*Pas 2 de 3*) i possibilitat de demanar ajuda a un familiar.
- **Consentiment explícit i en llenguatge planer** abans de qualsevol dada mèdica (RNF02).
- **Panell professional separat**, en versió web, amb més densitat d'informació per al personal mèdic.

## Wireframes

Corresponen als casos d'ús CU02, CU01 i CU11.

### 1. Pantalla d'inici (persona gran)
![Wireframe pantalla d'inici](../img/W1_inici.png)

Quatre accions principals (trucar, missatges, medicaments, salut) i el botó SOS.

### 2. Trucar a algú (CU02)
![Wireframe de contactes](../img/W2_contactes.png)

Contactes amb fotografia o inicial i la seva disponibilitat. El botó *Trucar* només apareix si el contacte està disponible.

### 3. Consentiment (CU01, passos 2-3)
![Wireframe de consentiment](../img/W3_consentiment.png)

Text breu i una casella grossa abans d'activar la secció mèdica. L'opció *Ara no* manté les funcions socials.

### 4. Formulari mèdic (CU01, passos 4-5)
![Wireframe del formulari mèdic](../img/W4_formulari.png)

Formulari per passos amb medicació editable. El botó *Ajuda* permet que un familiar l'ompli (alternatiu 4a).

### 5. Panell del personal mèdic (CU11)
![Wireframe del panell mèdic](../img/W5_panell_mediques.png)

Llista d'alertes ordenada per risc, amb el detall de la mesura, les dades autoritzades (clau vàlida 24 h) i les accions *Contactar*, *Avisar emergències* i *Registrar i tancar*.

