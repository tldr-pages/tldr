# jj config set

> Stel een configuratieoptie in op een opgegeven waarde.
> De waarde wordt opgegeven als TOML-expressie.
> Zie ook: `jj config unset`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-config-set>.

- Stel de gebruikersnaam in de configuratie op gebruikersniveau in:

`jj config {{[s|set]}} --user user.name "{{naam}}"`

- Stel het e-mailadres van de gebruiker in de configuratie op gebruikersniveau in:

`jj config {{[s|set]}} --user user.email "{{e-mail}}"`

- Stel een configuratieoptie in de configuratie op repositoryniveau in:

`jj config {{[s|set]}} --repo {{naam}} {{waarde}}`

- Stel een configuratieoptie in de configuratie op werkruimteniveau in:

`jj config {{[s|set]}} --workspace {{naam}} {{waarde}}`

- Stel een booleaanse configuratieoptie in:

`jj config {{[s|set]}} --user {{naam}} {{true|false}}`
