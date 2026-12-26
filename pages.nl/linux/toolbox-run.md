# toolbox run

> Voer een commando uit in een bestaande Toolbx-container.
> Zie ook: `toolbox enter`.
> Meer informatie: <https://manned.org/toolbox-run>.

- Voer een commando uit in een specifieke Toolbx-container:

`toolbox run {{[-c|--container]}} {{containernaam}} {{commando}}`

- Voer een commando uit in een Toolbx-container voor een specifieke release van een distributie:

`toolbox run {{[-d|--distro]}} {{distributie}} {{[-r|--release]}} {{release}} {{commando}}`

- Voer `emacs` uit in een Toolbx-container met de standaardimage voor een specifieke Fedora-release:

`toolbox run {{[-d|--distro]}} {{fedora}} {{[-r|--release]}} f{{versie}} {{emacs}}`
