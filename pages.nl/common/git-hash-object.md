# git hash-object

> Bereken de unieke hashsleutel van inhoud en maak optioneel een object van het opgegeven type aan.
> Meer informatie: <https://git-scm.com/docs/git-hash-object>.

- Bereken de object-ID zonder het op te slaan:

`git hash-object {{pad/naar/bestand}}`

- Bereken de object-ID en sla het op in de Git-database:

`git hash-object -w {{pad/naar/bestand}}`

- Bereken de object-ID met opgave van het objecttype:

`git hash-object -t {{blob|commit|tag|tree}} {{pad/naar/bestand}}`

- Bereken de object-ID van `stdin`:

`cat {{pad/naar/bestand}} | git hash-object --stdin`
