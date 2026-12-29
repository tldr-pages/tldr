# systemd-ask-password

> Vraag de gebruiker om een systeemwachtwoord.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-ask-password.html>.

- Vraag een systeemwachtwoord met een specifieke prompt:

`systemd-ask-password "{{prompt}}"`

- Geef een identificatie op voor de wachtwoordvraag:

`systemd-ask-password --id {{identificatie}} "{{prompt}}"`

- Gebruik een sleutelnaam in de kernel-keyring als cache voor het wachtwoord:

`systemd-ask-password --keyname {{sleutelnaam}} "{{prompt}}"`

- Stel een eigen time-out in voor de wachtwoordvraag:

`systemd-ask-password --timeout {{seconden}} "{{prompt}}"`

- Forceer het gebruik van een agentsysteem en vraag nooit op de huidige TTY:

`systemd-ask-password --no-tty "{{prompt}}"`

- Sla een wachtwoord op in de kernel-keyring zonder het te tonen:

`systemd-ask-password --no-output --keyname {{sleutelnaam}} "{{prompt}}"`

- Stuur een wachtwoord via een pipe naar een commando, waarbij het afsluitende regeleinde wordt verwijderd:

`systemd-ask-password -n | {{commando}}`

- Toon de help:

`systemd-ask-password {{[-h|--help]}}`
