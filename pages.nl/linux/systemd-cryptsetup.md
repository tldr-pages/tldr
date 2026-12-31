# systemd-cryptsetup

> Maak ontsleutelde mappings van versleutelde volumes aan of verwijder ze. Equivalent van `cryptsetup open` en `cryptsetup close`.
> De argumenten van dit commando worden precies zo geschreven als een regel in `/etc/crypttab`. Het wordt door systemd gebruikt om apparaten bij het opstarten te ontgrendelen.
> Zie ook: `cryptsetup`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptsetup.html>.

- Open een LUKS-volume en maak een ontsleutelde mapping aan op `/dev/mapper/mapping_naam`:

`systemd-cryptsetup attach {{mapping_naam}} {{/dev/sdXY}}`

- Open een LUKS-volume met extra opties en maak een ontsleutelde mapping aan op `/dev/mapper/mapping_naam`:

`systemd-cryptsetup attach {{mapping_naam}} {{/dev/sdXY}} none {{crypttab_opties}}`

- Open een LUKS-volume met een sleutelbestand en maak een ontsleutelde mapping aan op `/dev/mapper/mapping_naam`:

`systemd-cryptsetup attach {{mapping_naam}} {{/dev/sdXY}} {{pad/naar/sleutelbestand}} {{crypttab_opties}}`

- Verwijder een bestaande mapping:

`systemd-cryptsetup detach {{mapping_naam}}`
