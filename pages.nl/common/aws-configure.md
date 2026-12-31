# aws configure

> Beheer de configuratie van de AWS CLI.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/configure/>.

- Configureer de AWS CLI interactief (maakt een nieuwe configuratie aan of werkt de standaardconfiguratie bij):

`aws configure`

- Configureer een benoemd profiel voor de AWS CLI interactief (maakt een nieuw profiel aan of werkt een bestaand profiel bij):

`aws configure --profile {{profiel_naam}}`

- Toon de waarde van een specifieke configuratievariabele:

`aws configure get {{naam}}`

- Toon de waarde van een configuratievariabele in een specifiek profiel:

`aws configure get {{naam}} --profile {{profiel_naam}}`

- Stel de waarde van een specifieke configuratievariabele in:

`aws configure set {{naam}} {{waarde}}`

- Stel de waarde van een configuratievariabele in een specifiek profiel in:

`aws configure set {{naam}} {{waarde}} --profile {{profiel_naam}}`

- Toon de configuratie-items:

`aws configure list`

- Toon de configuratie-items van een specifiek profiel:

`aws configure list --profile {{profiel_naam}}`
