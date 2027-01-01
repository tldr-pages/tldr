# git mergetool

> Start tools voor het oplossen van mergeconflicten.
> Meer informatie: <https://git-scm.com/docs/git-mergetool>.

- Start de standaard mergetool om conflicten op te lossen:

`git mergetool`

- Toon geldige mergetools:

`git mergetool --tool-help`

- Start de mergetool met een opgegeven naam:

`git mergetool {{[-t|--tool]}} {{tool_naam}}`

- Vraag niet om bevestiging vóór elke aanroep van de mergetool:

`git mergetool {{[-y|--no-prompt]}}`

- Gebruik expliciet de GUI-mergetool (zie de configuratievariabele `merge.guitool`):

`git mergetool {{[-g|--gui]}}`

- Gebruik expliciet de gewone mergetool (zie de configuratievariabele `merge.tool`):

`git mergetool --no-gui`
