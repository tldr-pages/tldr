# mvn package

> Verpak de gecompileerde code van een Maven-project in het distribueerbare formaat (zoals een `.jar` of `.war`).
> Meer informatie: <https://manned.org/mvn>.

- Verpak een project:

`mvn package`

- Verpak een project en sla het uitvoeren van tests over:

`mvn package {{[-D|--define]}} skipTests`

- Verpak een project en forceer Maven om alle afhankelijkheden bij te werken:

`mvn package {{[-U|--update-snapshots]}}`
