# glab variable

> Beheer variabelen voor een GitLab-project of -groep.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/variable/_index.md>.

- Toon variabelen van het huidige project:

`glab variable list`

- Toon variabelen van een specifieke GitLab-groep:

`glab variable list {{[-g|--group]}} {{groep_naam}}`

- Toon de waarde van een specifieke variabele:

`glab variable get {{sleutel}}`

- Stel een projectvariabele in:

`glab variable set {{sleutel}} "{{waarde}}"`

- Stel een gemaskeerde en beveiligde variabele in voor een specifieke omgevingsscope:

`glab variable set {{sleutel}} "{{waarde}}" {{[-m|--masked]}} {{[-p|--protected]}} {{[-s|--scope]}} "{{scope}}"`

- Stel een variabele in met een specifiek type (standaard `env_var`):

`glab variable set {{sleutel}} "{{waarde}}" {{[-t|--type]}} {{env_var|file}}`

- Exporteer projectvariabelen als `KEY=VALUE`-paren:

`glab variable export {{[-F|--output]}} env`

- Verwijder een projectvariabele:

`glab variable delete {{sleutel}}`
