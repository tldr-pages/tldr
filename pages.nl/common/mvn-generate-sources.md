# mvn generate-sources

> Genereer broncode voor een Maven-project vóór de hoofdcompilatiefase.
> Deze fase wordt uitgevoerd na `initialize` en vóór `process-sources`.
> Meer informatie: <https://manned.org/mvn>.

- Voer alle lifecycle-fasen uit tot en met `generate-sources`:

`mvn generate-sources`

- Voer de volgende fase uit om resources te genereren:

`mvn generate-resources`

- Verwijder eerdere output en genereer de sources opnieuw:

`mvn clean generate-sources`
