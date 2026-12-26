# systemd-detect-virt

> Detecteer uitvoering in een gevirtualiseerde omgeving.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-detect-virt.html>.

- Toon detecteerbare virtualisatietechnologieën:

`systemd-detect-virt --list`

- Detecteer virtualisatie, toon het resultaat en geef statuscode nul terug bij uitvoering in een VM of container, en anders een code ongelijk aan nul:

`systemd-detect-virt`

- Controleer stil zonder iets te tonen:

`systemd-detect-virt {{[-q|--quiet]}}`

- Detecteer alleen containervirtualisatie:

`systemd-detect-virt {{[-c|--container]}}`

- Detecteer alleen hardwarevirtualisatie:

`systemd-detect-virt {{[-v|--vm]}}`

- Detecteer of je je in een `chroot`-omgeving bevindt:

`systemd-detect-virt {{[-r|--chroot]}}`
