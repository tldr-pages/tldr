# dolt clone

> Kloon een repository naar een nieuwe map.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-clone>.

- Kloon een bestaande repository naar een specifieke map (standaard de naam van de repository):

`dolt clone {{repository_url}} {{pad/naar/map}}`

- Kloon een bestaande repository en voeg een specifieke remote toe (standaard origin):

`dolt clone --remote {{remote_naam}} {{repository_url}}`

- Kloon een bestaande repository en haal alleen een specifieke branch op (standaard alle branches):

`dolt clone {{[-b|--branch]}} {{branchnaam}} {{repository_url}}`

- Kloon een repository met een AWS-regio (gebruikt de standaardregio van het profiel als er geen is opgegeven):

`dolt clone --aws-region {{regionaam}} {{repository_url}}`

- Kloon een repository met een AWS-credentialsbestand:

`dolt clone --aws-creds-file {{credentialsbestand}} {{repository_url}}`

- Kloon een repository met een AWS-credentialsprofiel (gebruikt het standaardprofiel als er geen is opgegeven):

`dolt clone --aws-creds-profile {{profielnaam}} {{repository_url}}`

- Kloon een repository met een AWS-credentialstype:

`dolt clone --aws-creds-type {{credentialstype}} {{repository_url}}`
