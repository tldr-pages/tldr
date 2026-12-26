# ssh-copy-id

> Installeer je publieke sleutel in de `authorized_keys` van een externe machine.
> Meer informatie: <https://manned.org/ssh-copy-id>.

- Kopieer je sleutels naar de externe machine:

`ssh-copy-id {{gebruikersnaam}}@{{externe_host}}`

- Kopieer de opgegeven publieke sleutel naar de externe machine:

`ssh-copy-id -i {{pad/naar/certificaat}} {{gebruikersnaam}}@{{externe_host}}`

- Kopieer de opgegeven publieke sleutel naar de externe machine met een specifieke poort:

`ssh-copy-id -i {{pad/naar/certificaat}} -p {{poort}} {{gebruikersnaam}}@{{externe_host}}`
