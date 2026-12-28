# systemd-firstboot

> Initialiseer basis-systeeminstellingen bij of vóór de eerste keer opstarten van een systeem.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-firstboot.html>.

- Werk op de opgegeven map in plaats van de rootmap van het hostsysteem:

`sudo systemd-firstboot --root {{pad/naar/root_map}}`

- Stel de toetsenbordindeling van het systeem in:

`sudo systemd-firstboot --keymap {{toetsenbordindeling}}`

- Stel de hostnaam van het systeem in:

`sudo systemd-firstboot --hostname {{hostnaam}}`

- Stel het wachtwoord van de rootgebruiker in:

`sudo systemd-firstboot --root-password {{wachtwoord}}`

- Vraag de gebruiker interactief om een specifieke basisinstelling:

`sudo systemd-firstboot --prompt {{instelling}}`

- Forceer het schrijven van configuratie, ook als de betreffende bestanden al bestaan:

`sudo systemd-firstboot --force`

- Verwijder alle bestaande bestanden die door `systemd-firstboot` zijn geconfigureerd:

`sudo systemd-firstboot --reset`

- Verwijder het wachtwoord van de rootgebruiker van het systeem:

`sudo systemd-firstboot --delete-root-password`
