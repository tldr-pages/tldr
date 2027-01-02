# aws accessanalyzer

> Analyseer en beoordeel resourcebeleid om mogelijke beveiligingsrisico's te identificeren.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/>.

- Maak een nieuwe Access Analyzer aan:

`aws accessanalyzer create-analyzer --analyzer-name {{analyzer_naam}} --type {{type}} --tags {{tags}}`

- Verwijder een bestaande Access Analyzer:

`aws accessanalyzer delete-analyzer --analyzer-arn {{analyzer_arn}}`

- Toon details van een specifieke Access Analyzer:

`aws accessanalyzer get-analyzer --analyzer-arn {{analyzer_arn}}`

- Toon alle Access Analyzers:

`aws accessanalyzer list-analyzers`

- Werk de instellingen van een Access Analyzer bij:

`aws accessanalyzer update-analyzer --analyzer-arn {{analyzer_arn}} --tags {{nieuwe_tags}}`

- Maak een nieuwe archiefregel voor een Access Analyzer aan:

`aws accessanalyzer create-archive-rule --analyzer-arn {{analyzer_arn}} --rule-name {{regel_naam}} --filter {{filter}}`

- Verwijder een archiefregel van een Access Analyzer:

`aws accessanalyzer delete-archive-rule --analyzer-arn {{analyzer_arn}} --rule-name {{regel_naam}}`

- Toon alle archiefregels van een Access Analyzer:

`aws accessanalyzer list-archive-rules --analyzer-arn {{analyzer_arn}}`
