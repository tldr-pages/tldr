# jj tag list

> Toon tags in een `jj`-repository.
> Zie ook: `jj tag delete`, `jj tag set`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-tag-list>.

- Toon alle tags:

`jj tag {{[l|list]}}`

- Toon tags die overeenkomen met een patroon:

`jj tag {{[l|list]}} "{{patroon}}"`

- Toon tags die overeenkomen met een deelstringpatroon:

`jj tag {{[l|list]}} "{{substring:release}}"`

- Toon tags gesorteerd op committerdatum (nieuwste eerst):

`jj tag {{[l|list]}} --sort committer-date-`

- Toon tags gesorteerd op naam in aflopende volgorde:

`jj tag {{[l|list]}} --sort name-`

- Toon tags met een aangepaste sjabloon:

`jj tag {{[l|list]}} {{[-T|--template]}} "{{sjabloon}}"`
