# ssh-add

> Beheer geladen SSH-sleutels in de `ssh-agent`.
> Zorg ervoor dat `ssh-agent` actief is, zodat de sleutels erin geladen kunnen worden.
> Meer informatie: <https://man.openbsd.org/ssh-add>.

- Voeg de standaard SSH-sleutels in `~/.ssh` toe aan de ssh-agent:

`ssh-add`

- Voeg een specifieke sleutel toe aan de `ssh-agent`:

`ssh-add {{pad/naar/privésleutel}}`

- Toon de vingerafdrukken van de momenteel geladen sleutels:

`ssh-add -l`

- Verwijder een sleutel uit de `ssh-agent`:

`ssh-add -d {{pad/naar/privésleutel}}`

- Verwijder alle momenteel geladen sleutels uit de `ssh-agent`:

`ssh-add -D`

- Voeg een sleutel toe aan de `ssh-agent` en de sleutelhanger:

`ssh-add -K {{pad/naar/privésleutel}}`
