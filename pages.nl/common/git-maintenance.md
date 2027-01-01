# git maintenance

> Voer taken uit om de gegevens van een Git-repository te optimaliseren.
> Meer informatie: <https://git-scm.com/docs/git-maintenance>.

- Registreer de huidige repository in de lijst van repositories van de gebruiker waarop dagelijks onderhoud wordt uitgevoerd:

`git maintenance register`

- Plan onderhoudstaken om elk uur op de huidige repository te draaien:

`git maintenance start`

- Stop het achtergrondonderhoudsschema voor de huidige repository:

`git maintenance stop`

- Verwijder de huidige repository uit de onderhoudslijst van de gebruiker:

`git maintenance unregister`

- Voer een specifieke onderhoudstaak uit op de huidige repository:

`git maintenance run --task {{commit-graph|gc|incremental-repack|loose-objects|pack-refs|prefetch}}`
