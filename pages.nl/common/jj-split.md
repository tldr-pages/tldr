# jj split

> Splits een revisie in tweeën.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-split>.

- Splits de opgegeven revisie interactief in twee en plaats de tweede revisie erbovenop:

`jj split {{[-r|--revision]}} {{revisie}}`

- Splits overeenkomende bestanden af van de opgegeven revisie:

`jj split {{[-r|--revision]}} {{revisie}} {{fileset}}`

- Splits de opgegeven revisie en plaats de tweede revisie bovenop de opgegeven bestemming(en):

`jj split {{[-r|--revision]}} {{revisie}} {{[-d|--destination]}} {{revset}}`

- Splits de opgegeven revisie en plaats de tweede revisie vóór en/of na andere revisie(s):

`jj split {{[-r|--revision]}} {{revisie}} {{[-B|--insert-before]}} {{revset}} {{[-A|--insert-after]}} {{revset}}`

- Splits de opgegeven revisie in twee parallelle revisies:

`jj split {{[-r|--revision]}} {{revisie}} {{[-p|--parallel]}}`
