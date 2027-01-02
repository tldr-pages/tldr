# git bulk

> Voer bewerkingen uit op meerdere Git-repositories.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-bulk>.

- Registreer de huidige map als werkruimte:

`git bulk --addcurrent {{werkruimte_naam}}`

- Registreer een werkruimte voor bulkbewerkingen:

`git bulk --addworkspace {{werkruimte_naam}} /{{pad/naar/repository}}`

- Kloon een repository in een specifieke map en registreer de repository daarna als werkruimte:

`git bulk --addworkspace {{werkruimte_naam}} /{{pad/naar/bovenliggende_map}} --from {{externe_repository_locatie}}`

- Kloon repositories uit een door nieuwe regels gescheiden lijst van externe locaties en registreer ze daarna als werkruimtes:

`git bulk --addworkspace {{werkruimte_naam}} /{{pad/naar/hoofdmap}} --from /{{pad/naar/bestand}}`

- Toon alle geregistreerde werkruimtes:

`git bulk --listall`

- Voer een Git-commando uit op de repositories van de huidige werkruimte:

`git bulk {{commando}} {{commando_argumenten}}`

- Verwijder een specifieke werkruimte:

`git bulk --removeworkspace {{werkruimte_naam}}`

- Verwijder alle werkruimtes:

`git bulk --purge`
