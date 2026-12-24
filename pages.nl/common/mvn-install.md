# mvn install

> Installeer externe Maven-afhankelijkheden en bouw het project.
> Meer informatie: <https://manned.org/mvn>.

- Compileer, test, verpak en installeer het project in de lokale repository:

`mvn install`

- Sla tests over tijdens de installatie:

`mvn install {{[-D|--define]}} skipTests`

- Forceer het bijwerken van afhankelijkheden vóór de installatie:

`mvn install {{[-U|--update-snapshots]}}`

- Sla het compileren en uitvoeren van tests over:

`mvn install {{[-D|--define]}} maven.test.skip=true`
