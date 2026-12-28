# aws codeartifact

> Beheer CodeArtifact-repositories, domeinen, pakketten, pakketversies en assets.
> CodeArtifact is een artifact-repository dat compatibel is met populaire pakketbeheerders en buildtools zoals Maven, Gradle, npm, Yarn, Twine, pip, NuGet en SwiftPM.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/codeartifact/>.

- Toon beschikbare domeinen voor je AWS-account:

`aws codeartifact list-domains`

- Genereer inloggegevens voor een specifieke pakketbeheerder:

`aws codeartifact login --tool {{npm|pip|twine}} --domain {{jouw_domein}} --repository {{repository_naam}}`

- Toon de endpoint-URL van een CodeArtifact-repository:

`aws codeartifact get-repository-endpoint --domain {{jouw_domein}} --repository {{repository_naam}} --format {{npm|pypi|maven|nuget|generic}}`

- Toon de help:

`aws codeartifact help`

- Toon de help voor een specifiek subcommando:

`aws codeartifact {{subcommand}} help`
