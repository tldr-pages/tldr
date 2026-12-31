# virt-admin

> Beheer en monitor de libvirt-daemon, inclusief verbonden clients, serverinstellingen, logging en daemongedrag.
> Meer informatie: <https://libvirt.org/manpages/virt-admin.html>.

- Start de interactieve beheershell:

`virt-admin`

- Maak verbinding met een specifieke daemon en toon de versie:

`virt-admin {{[-c|--connect]}} {{virtqemud:///system}} version`

- Toon clients die met een server verbonden zijn:

`sudo virt-admin client-list {{server}}`

- Toon informatie over een specifieke verbonden client:

`sudo virt-admin client-info {{server}} {{client_id}}`

- Geef de daemon de opdracht om netjes af te sluiten:

`sudo virt-admin daemon-shutdown`

- Toon de help:

`virt-admin help`
