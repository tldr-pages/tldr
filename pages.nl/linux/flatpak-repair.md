# flatpak repair

> Controleer een Flatpak-installatie op problemen en los ze op.
> Opmerking: zonder rootrechten meldt het repareren van de systeeminstallatie alleen problemen, alsof `--dry-run` was gebruikt.
> Zie ook: `flatpak`.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-repair>.

- Repareer de systeembrede installatie:

`sudo flatpak repair`

- Repareer de installatie van de huidige gebruiker:

`flatpak repair {{[-u|--user]}}`

- Meld alleen problemen zonder wijzigingen aan te brengen:

`flatpak repair --dry-run`

- Installeer alle applicaties en runtimes opnieuw:

`sudo flatpak repair --reinstall-all`
