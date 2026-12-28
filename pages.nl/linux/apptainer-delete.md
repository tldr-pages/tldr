# apptainer delete

> Verwijder containerimages uit een externe bibliotheek.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_delete.html>.

- Verwijder een image uit de Container Library:

`apptainer delete library://{{gebruiker/collectie/container}}:{{tag}}`

- Verwijder een image voor een specifieke architectuur:

`apptainer delete {{[-A|--arch]}} {{amd64|arm64|ppc64le}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Forceer het verwijderen van een image zonder bevestiging:

`apptainer delete {{[-F|--force]}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Verwijder een image van een specifieke bibliotheekserver:

`apptainer delete --library {{https://library.example.com}} library://{{gebruiker/collectie/container}}:{{tag}}`

- Verwijder een image via HTTP in plaats van HTTPS:

`apptainer delete --no-https library://{{hostnaam/gebruiker/collectie/container}}:{{tag}}`

- Toon de help:

`apptainer delete {{[-h|--help]}}`
