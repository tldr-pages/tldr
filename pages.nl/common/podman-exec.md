# podman exec

> Voer een commando uit in een draaiende container.
> Meer informatie: <https://docs.podman.io/en/latest/markdown/podman-exec.1.html>.

- Open een interactieve shell in een draaiende container:

`podman exec {{[-it|--interactive --tty]}} {{containernaam}} {{sh}}`

- Voer een commando op de achtergrond (detached) uit in een draaiende container:

`podman exec {{[-d|--detach]}} {{containernaam}} {{commando}}`

- Voer een commando uit in een specifieke werkmap:

`podman exec {{[-it|--interactive --tty]}} {{[-w|--workdir]}} {{pad/naar/map}} {{containernaam}} {{commando}}`

- Voer een commando uit als een specifieke gebruiker:

`podman exec {{[-u|--user]}} {{gebruiker}} {{containernaam}} {{commando}}`

- Voer een commando uit met een ingestelde omgevingsvariabele:

`podman exec {{[-e|--env]}} {{variabelenaam}}={{waarde}} {{containernaam}} {{commando}}`

- Voer een commando uit in de laatst aangemaakte container (niet beschikbaar op macOS en Windows):

`podman exec {{[-l|--latest]}} {{commando}}`
