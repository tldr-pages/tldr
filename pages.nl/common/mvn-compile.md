# mvn compile

> Compileer de broncode van een Maven-project.
> Meer informatie: <https://manned.org/mvn>.

- Compileer de broncode van het project:

`mvn compile`

- Verwijder gecompileerde bestanden en compileer opnieuw:

`mvn clean compile`

- Compileer een specifieke module in een project met meerdere modules:

`mvn compile {{[-pl|--projects]}} {{modulenaam}}`

- Sla tests over tijdens het compileren:

`mvn compile {{[-D|--define]}} skipTests`
