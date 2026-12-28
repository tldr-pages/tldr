# systemd-hwdb

> Hulpmiddel voor het beheer van de hardwaredatabase.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-hwdb.html>.

- Werk de binaire hardwaredatabase in `/etc/udev` bij:

`sudo systemd-hwdb update`

- Doorzoek de hardwaredatabase en toon het resultaat voor een specifieke modalias:

`systemd-hwdb query {{modalias}}`

- Werk de binaire hardwaredatabase bij en geef bij een parseerfout een afsluitwaarde ongelijk aan nul terug:

`sudo systemd-hwdb {{[-s|--strict]}} update`

- Werk de binaire hardwaredatabase in `/usr/lib/udev` bij:

`sudo systemd-hwdb --usr update`

- Werk de binaire hardwaredatabase in het opgegeven rootpad bij:

`systemd-hwdb {{[-r|--root]}} {{pad/naar/root}} update`
