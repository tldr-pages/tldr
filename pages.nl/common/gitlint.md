# gitlint

> De Git-commitberichtlinter controleert je commitberichten op stijl.
> Meer informatie: <https://jorisroovers.com/gitlint/>.

- Controleer het laatste commitbericht:

`gitlint`

- Lint een specifieke reeks commits:

`gitlint --commits {{enkel_refspec_argument}}`

- Gebruik een map of Python-module met extra door de gebruiker gedefinieerde regels:

`gitlint --extra-path {{pad/naar/map}}`

- Start een specifieke CI-job:

`gitlint --target {{pad/naar/doelmap}}`

- Lint een commitbericht uit een specifiek bestand:

`gitlint --msg-filename {{pad/naar/bestand}}`

- Lees de meta-informatie van gestagede commits uit de lokale repository:

`gitlint --staged`
