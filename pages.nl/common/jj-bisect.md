# jj bisect

> Vind een foute revisie via bisectie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-bisect>.

- Vind de eerste foute revisie in een bereik door een testcommando uit te voeren:

`jj bisect run {{[-r|--range]}} {{goede_revisie}}..{{foute_revisie}} {{commando}}`

- Vind de eerste foute revisie met een shellcommando:

`jj bisect run {{[-r|--range]}} {{goede_revisie}}..{{foute_revisie}} -- bash -c "{{commando}}"`

- Vind de eerste goede revisie in plaats van de eerste foute:

`jj bisect run {{[-r|--range]}} {{goede_revisie}}..{{foute_revisie}} --find-good {{commando}}`

- Vind de eerste revisie waarin een bestand is toegevoegd:

`jj bisect run {{[-r|--range]}} {{goede_revisie}}..{{foute_revisie}} --find-good -- test -f {{pad/naar/bestand}}`
