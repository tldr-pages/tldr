# apptainer capability

> Beheer Linux-capabilities voor gebruikers en groepen.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_capability.html>.

- Toon alle beschikbare Linux-capabilities:

`apptainer capability avail`

- Toon beschrijvingen van specifieke capabilities:

`apptainer capability avail {{cap_chown,cap_net_raw,...}}`

- Toon capabilities voor alle gebruikers en groepen:

`apptainer capability list`

- Toon capabilities voor een specifieke gebruiker of groep:

`apptainer capability list {{gebruikersnaam|groepsnaam}}`

- Voeg capabilities toe aan een gebruiker:

`sudo apptainer capability add {{[-u|--user]}} {{gebruikersnaam}} {{cap_net_raw,cap_chown,...}}`

- Voeg capabilities toe aan een groep:

`sudo apptainer capability add {{[-g|--group]}} {{groepsnaam}} {{cap_net_raw,cap_chown,...}}`

- Verwijder capabilities van een gebruiker:

`sudo apptainer capability drop {{[-u|--user]}} {{gebruikersnaam}} {{cap_net_raw,cap_chown,...}}`

- Verwijder alle capabilities van een gebruiker:

`sudo apptainer capability drop {{[-u|--user]}} {{gebruikersnaam}} all`
