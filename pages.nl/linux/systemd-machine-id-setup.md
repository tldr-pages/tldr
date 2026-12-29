# systemd-machine-id-setup

> Initialiseer de machine-ID die bij installatie in `/etc/machine-id` wordt opgeslagen met een toegewezen of willekeurig gegenereerde ID.
> Opmerking: Gebruik altijd `sudo` om deze commando's uit te voeren, omdat ze verhoogde rechten vereisen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-machine-id-setup.html>.

- Toon de gegenereerde of vastgelegde machine-ID:

`systemd-machine-id-setup --print`

- Geef een imagebeleid op:

`systemd-machine-id-setup --image-policy {{jouw_beleid}}`

- Toon de uitvoer als JSON:

`sudo systemd-machine-id-setup --json pretty`

- Werk op een schijfimage in plaats van een mapstructuur:

`systemd-machine-id-setup --image /{{pad/naar/image}}`
