# jj tag delete

> Verwijder tags in een `jj`-repository.
> Zie ook: `jj tag list`, `jj tag set`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-tag-delete>.

- Verwijder een tag:

`jj tag {{[d|delete]}} {{tag_naam}}`

- Verwijder meerdere tags:

`jj tag {{[d|delete]}} {{tag1 tag2 ...}}`

- Verwijder tags die overeenkomen met een `glob`-patroon:

`jj tag {{[d|delete]}} "{{glob:v1.*}}"`

- Verwijder tags die overeenkomen met een deelstringpatroon:

`jj tag {{[d|delete]}} "{{substring:release}}"`

- Verwijder een tag op exacte naam:

`jj tag {{[d|delete]}} "{{exact:v1.0.0}}"`
