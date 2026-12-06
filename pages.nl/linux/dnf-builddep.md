# dnf builddep

> Installeer afhankelijkheden om een bepaald pakket te bouwen.
> Niet standaard onderdeel van `dnf`, maar ondersteund via `dnf-plugins-core`.
> Meer informatie: <https://dnf-plugins-core.readthedocs.io/en/latest/builddep.html>.

- Installeer afhankelijkheden voor een bepaald pakket:

`dnf builddep {{pad/naar/specificatie.spec}}`

- Installeer afhankelijkheden voor een bepaald pakket, maar negeer niet-beschikbare afhankelijkheden:

`dnf builddep --skip-unavailable {{pad/naar/specificatie.spec}}`

- Definieer de RPM-macro als een bepaalde expressie:

`dnf builddep {{[-D|--define]}} '{{expressie}}'`

- Definieer een argument voor een `.spec`-bestandspad:

`dnf builddep --spec {{argument}}`

- Definieer een argument voor een `.rpm`-bestandspad:

`dnf builddep --srpm {{argument}}`

- Toon help:

`dnf builddep --help-cmd`
