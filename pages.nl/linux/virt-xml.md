# virt-xml

> Bewerk libvirt-domein-XML-bestanden met expliciete commandoregelopties.
> Opmerking: `domein` verwijst naar de naam, UUID of ID van de bestaande VM's.
> Zie ook: `virsh`.
> Meer informatie: <https://github.com/virt-manager/virt-manager/blob/main/man/virt-xml.rst>.

- Toon alle subopties van een specifieke optie:

`virt-xml --{{optie}}=?`

- Toon alle subopties voor disk, network en boot:

`virt-xml --disk=? --network=? --boot=?`

- Bewerk een waarde voor een specifiek domein:

`virt-xml {{domein}} --edit --{{optie}} {{suboptie}}={{nieuwe_waarde}}`

- Wijzig de beschrijving van een specifiek domein:

`virt-xml {{domein}} --edit --metadata description="{{nieuwe_beschrijving}}"`

- Schakel het opstartapparaatmenu voor een specifiek domein in/uit:

`virt-xml {{domein}} --edit --boot bootmenu={{on|off}}`

- Koppel een USB-hub van de host aan een draaiende VM (voer `lsusb` uit om een lijst van USB-apparaten met hun ID's te zien):

`virt-xml {{domein}} --update --add-device --hostdev {{bus}}.{{apparaat}}`
