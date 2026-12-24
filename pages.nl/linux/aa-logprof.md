# aa-logprof

> Werk AppArmor-beveiligingsprofielen interactief bij op basis van gelogde overtredingen.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-logprof.8>.

- Bekijk en werk profielen interactief bij op basis van systeemlogs:

`sudo aa-logprof`

- Gebruik een specifieke map voor AppArmor-profielen:

`sudo aa-logprof {{[-d|--dir]}} /{{pad/naar/profielen}}`

- Gebruik een specifiek logbestand in plaats van het standaardbestand:

`sudo aa-logprof {{[-f|--file]}} /{{pad/naar/logbestand}}`

- Negeer alle logitems vóór de opgegeven markering:

`sudo aa-logprof {{[-m|--logmark]}} "{{logmarkeringstekst}}"`

- Toon help:

`aa-logprof {{[-h|--help]}}`
