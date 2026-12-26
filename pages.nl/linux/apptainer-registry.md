# apptainer registry

> Beheer authenticatie bij OCI-/Docker-registries.
> Zie ook: `apptainer pull`, `apptainer push`.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_registry.html>.

- Toon alle geconfigureerde registry-inloggegevens:

`apptainer registry list`

- Log in bij een registry met een gebruikersnaam (om het wachtwoord wordt gevraagd):

`apptainer registry login {{[-u|--username]}} {{gebruikersnaam}} docker://{{registry}}`

- Log in bij een eigen OCI-registry:

`apptainer registry login {{[-u|--username]}} {{gebruikersnaam}} oras://{{registry}}`

- Log in met gebruikersnaam en wachtwoord:

`apptainer registry login {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} docker://{{registry}}`

- Log in met een wachtwoord van `stdin`:

`echo "{{wachtwoord}}" | apptainer registry login {{[-u|--username]}} {{gebruikersnaam}} --password-stdin docker://{{registry}}`

- Log in met een eigen authenticatiebestand:

`apptainer registry login --authfile {{pad/naar/auth.json}} {{[-u|--username]}} {{gebruikersnaam}} docker://{{registry}}`

- Log uit bij een registry:

`apptainer registry logout docker://{{registry}}`

- Log uit met een eigen authenticatiebestand:

`apptainer registry logout --authfile {{pad/naar/auth.json}} docker://{{registry}}`
