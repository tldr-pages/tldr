# conda init

> Initialiseer conda voor interactie met de shell.
> De meeste shells moeten worden gesloten en opnieuw gestart om wijzigingen door te voeren.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/init.html>.

- Initialiseer een specifieke shell (indien niet opgegeven, standaard `bash` voor UNIX en `powershell` voor Windows):

`conda init {{zsh|bash|powershell|fish|tcsh|xonsh}}`

- Initialiseer alle beschikbare shells:

`conda init --all`

- Initialiseer conda voor alle gebruikers op het systeem:

`conda init --system`

- Initialiseer conda niet voor de huidige gebruiker:

`conda init --no-user`

- Voeg de map `condabin/` toe aan `$PATH`:

`conda init --condabin`

- Maak de effecten van de laatste `conda init` ongedaan:

`conda init --reverse`
