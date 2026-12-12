# cs install

> Installeer een applicatie in de installatiemap die is geconfigureerd bij het installeren van `cs` (om het binaire bestand te kunnen laden, voeg je het commando `$ eval "$(cs install --env)"` toe aan je `.bash_profile`).
> Meer informatie: <https://get-coursier.io/docs/cli-install>.

- Installeer een specifieke applicatie:

`cs install {{applicatienaam}}`

- Installeer een specifieke versie van een applicatie:

`cs install {{applicatienaam}}:{{applicatieversie}}`

- Zoek een applicatie op een specifieke naam:

`cs search {{deel_van_applicatienaam}}`

- Werk een specifieke applicatie bij indien beschikbaar:

`cs update {{applicatienaam}}`

- Werk alle geïnstalleerde applicaties bij:

`cs update`

- Verwijder een specifieke applicatie:

`cs uninstall {{applicatienaam}}`

- Toon alle geïnstalleerde applicaties:

`cs list`

- Geef specifieke Java-opties door aan een geïnstalleerde applicatie:

`{{applicatienaam}} {{-Jjava_optie_naam1=waarde1 -Jjava_optie_naam2=waarde2 ...}}`
