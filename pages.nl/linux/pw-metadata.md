# pw-metadata

> Volg, stel in en verwijder metadata van PipeWire-objecten.
> Zie ook: `pipewire`, `pw-mon`, `pw-cli`.
> Meer informatie: <https://docs.pipewire.org/page_man_pw-metadata_1.html>.

- Toon metadata in de naam `default`:

`pw-metadata`

- Toon metadata met ID 0 in `settings`:

`pw-metadata {{[-n|--name]}} settings 0`

- Toon alle beschikbare metadata-objecten:

`pw-metadata {{[-l|--list]}}`

- Blijf draaien en log de wijzigingen in de metadata:

`pw-metadata {{[-m|--monitor]}}`

- Verwijder alle metadata:

`pw-metadata {{[-d|--delete]}}`

- Stel `log.level` in op 1 in `settings`:

`pw-metadata {{[-n|--name]}} settings {{0}} log.level 1`

- Toon de help:

`pw-metadata {{[-h|--help]}}`
