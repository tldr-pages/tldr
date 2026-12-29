# jj fix

> Werk bestanden bij met opmaakcorrecties of andere inhoudelijke transformaties.
> Revisies kunnen achteraf worden bekeken met `jj op show -p`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-fix>.

- Corrigeer gewijzigde bestanden in alle aanpasbare revisies die met de werkkopie-commit verbonden zijn:

`jj fix`

- Corrigeer gewijzigde bestanden in de opgegeven revisie(s) en hun nakomelingen:

`jj fix {{[-s|--source]}} {{revsets}}`

- Corrigeer bestanden alleen in de werkkopie-commit:

`jj fix {{[-s|--source]}} @`

- Corrigeer alleen een specifiek bestand of een specifieke map:

`jj fix {{pad/naar/bestand_of_map}}`

- Corrigeer alle regels in plaats van alleen de gewijzigde regels:

`jj fix {{[-a|--all-lines]}}`

- Formatteer alle regels in een specifiek bestand:

`jj fix {{[-a|--all-lines]}} {{pad/naar/bestand}}`

- Corrigeer naast gewijzigde bestanden ook ongewijzigde bestanden in de hele repository:

`jj fix --include-unchanged-files`

- Corrigeer naast gewijzigde bestanden ook ongewijzigde bestanden voor specifieke paden:

`jj fix --include-unchanged-files {{pad/naar/bestand_of_map}}`
