# apt-file

> Zoek naar bestanden in `apt`-pakketten, ook in pakketten die nog niet geïnstalleerd zijn.
> Meer informatie: <https://manned.org/apt-file>.

- Werk de metadatadatabase bij:

`sudo apt update`

- Zoek naar pakketten die het opgegeven bestand of pad bevatten:

`apt-file {{[find|search]}} {{pad/naar/bestand}}`

- Toon de inhoud van een specifiek pakket:

`apt-file list {{pakket}}`

- Zoek naar pakketten die overeenkomen met de `regex`:

`apt-file {{[find|search]}} {{[-x|--regexp]}} {{regex}}`
