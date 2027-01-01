# git grep

> Zoek naar strings in gevolgde bestanden in een repository.
> Accepteert veel van dezelfde opties als het gewone `grep`.
> Meer informatie: <https://git-scm.com/docs/git-grep>.

- Zoek naar een string in bestanden in de huidige `HEAD`:

`git grep "{{zoekstring}}"`

- Zoek naar een string in bestanden die overeenkomen met een `glob`-patroon in de huidige `HEAD`:

`git grep "{{zoekstring}}" -- "{{*.ext}}"`

- Zoek naar een string, inclusief submodules:

`git grep --recurse-submodules "{{zoekstring}}"`

- Zoek naar een string op een specifiek punt in de geschiedenis:

`git grep "{{zoekstring}}" {{HEAD~2}}`

- Zoek naar een string in alle branches en de volledige geschiedenis:

`git grep "{{zoekstring}}" $(git rev-list --all)`
