# toolbox create

> Maak een nieuwe Toolbx-container aan.
> Meer informatie: <https://manned.org/toolbox-create>.

- Maak een Toolbx-container aan voor een specifieke distributie:

`toolbox create {{[-d|--distro]}} {{distributie}}`

- Maak een Toolbx-container aan voor een specifieke release van de huidige distributie:

`toolbox create {{[-r|--release]}} {{release}}`

- Maak een Toolbx-container aan met een aangepaste image:

`toolbox create {{[-i|--image]}} {{naam}}`

- Maak een Toolbx-container aan vanuit een aangepaste Fedora-image:

`toolbox create {{[-i|--image]}} {{quay.io/fedora/fedora:tag}}`

- Maak een Toolbx-container aan met de standaardimage voor een specifieke Fedora-release:

`toolbox create {{[-d|--distro]}} {{fedora}} {{[-r|--release]}} f{{versie}}`
