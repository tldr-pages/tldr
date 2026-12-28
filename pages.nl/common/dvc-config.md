# dvc config

> Laag-niveau-commando om eigen configuratie-opties voor dvc-repositories te beheren.
> Deze configuraties kunnen op project-, lokaal, globaal of systeemniveau staan.
> Meer informatie: <https://doc.dvc.org/command-reference/config>.

- Toon de naam van de standaardremote:

`dvc config core.remote`

- Stel de standaardremote van het project in:

`dvc config core.remote {{remote_naam}}`

- Verwijder de standaardremote van het project:

`dvc config {{[-u|--unset]}} core.remote`

- Toon de configuratiewaarde van een opgegeven sleutel voor het huidige project:

`dvc config {{sleutel}}`

- Stel de configuratiewaarde van een sleutel in op projectniveau:

`dvc config {{sleutel}} {{waarde}}`

- Verwijder een configuratiewaarde op projectniveau voor een opgegeven sleutel:

`dvc config {{[-u|--unset]}} {{sleutel}}`

- Stel een configuratiewaarde in op lokaal, globaal of systeemniveau:

`dvc config --{{local|global|system}} {{sleutel}} {{waarde}}`
