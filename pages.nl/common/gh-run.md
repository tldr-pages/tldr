# gh run

> Bekijk, voer uit en volg recente GitHub Actions-workflowruns.
> Meer informatie: <https://cli.github.com/manual/gh_run>.

- Selecteer interactief een run om informatie over de jobs te zien:

`gh run view`

- Toon informatie over een specifieke run:

`gh run view {{workflow_run_nummer}}`

- Toon informatie over de stappen van een job:

`gh run view {{[-j|--job]}} {{job_nummer}}`

- Toon het log van een job:

`gh run view {{[-j|--job]}} {{job_nummer}} --log`

- Controleer een specifieke workflow en sluit af met een status ongelijk aan nul als de run is mislukt:

`gh run view {{workflow_run_nummer}} --exit-status && {{echo "run pending or passed"}}`

- Selecteer interactief een actieve run en wacht tot deze klaar is:

`gh run watch`

- Toon de jobs van een run en wacht tot deze klaar is:

`gh run watch {{workflow_run_nummer}}`

- Voer een specifieke workflow opnieuw uit:

`gh run rerun {{workflow_run_nummer}}`
