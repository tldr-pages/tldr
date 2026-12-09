# mvn dependency

> Beheer en analyseer de afhankelijkheden van een Maven-project.
> Biedt goals voor het bekijken, oplossen en kopiëren van projectafhankelijkheden.
> Meer informatie: <https://maven.apache.org/plugins/maven-dependency-plugin/usage.html>.

- Voeg een afhankelijkheid toe:

`mvn dependency:add -Dgav={{groep_id}}:{{artefact_id}}:{{versie}}`

- Toon de volledige afhankelijkheidsboom, inclusief directe en transitieve afhankelijkheden:

`mvn dependency:tree`

- Analyseer de afhankelijkheden en markeer ongebruikte of niet-gedeclareerde afhankelijkheden:

`mvn dependency:analyze`

- Kopieer alle projectafhankelijkheden (standaard naar `target/dependency/`):

`mvn dependency:copy-dependencies`

- Los alle projectafhankelijkheden op en download ze naar de lokale Maven-repository:

`mvn dependency:resolve`

- Forceer Maven om alle afhankelijkheden vanuit externe repositories bij te werken:

`mvn dependency:resolve {{[-U|--update-snapshots]}}`
