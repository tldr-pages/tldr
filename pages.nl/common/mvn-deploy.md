# mvn deploy

> Voeg een artefact toe aan een externe repository.
> Meer informatie: <https://manned.org/mvn>.

- Kopieer het uiteindelijke artefact naar de externe repository die is geconfigureerd in het bestand `settings.xml`:

`mvn deploy`

- Kopieer een artefact dat niet met Maven is gebouwd naar de externe repository:

`mvn deploy:deploy-file {{[-D|--define]}} url={{URLVanDeExterneRepository}} {{[-D|--define]}} repositoryId={{ServerIdUitSettingsXML}} {{[-D|--define]}} file={{TeDeployenBestand}}`
