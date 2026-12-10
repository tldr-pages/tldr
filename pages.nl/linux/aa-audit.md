# aa-audit

> Zet AppArmor-beveiligingsprofielen in auditmodus.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-audit.8>.

- Zet een profiel in auditmodus:

`sudo aa-audit {{profielnaam}}`

- Zet meerdere profielen in auditmodus:

`sudo aa-audit {{profiel1 profiel2 ...}}`

- Zet een profiel uit een specifieke map in auditmodus:

`sudo aa-audit {{[-d|--dir]}} /{{pad/naar/profielen}} {{profielnaam}}`

- Forceer de auditmodus, ook als die al is toegepast:

`sudo aa-audit --force {{profielnaam}}`

- Zet een profiel in auditmodus zonder het opnieuw te laden:

`sudo aa-audit --no-reload {{profielnaam}}`

- Verwijder de auditmodus van een profiel:

`sudo aa-audit {{[-r|--remove]}} {{profielnaam}}`

- Toon help:

`aa-audit {{[-h|--help]}}`
