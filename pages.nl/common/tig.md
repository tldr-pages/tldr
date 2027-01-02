# tig

> Een configureerbare `ncurses`-gebaseerde TUI voor Git.
> Zie ook: `gitui`, `git-gui`.
> Meer informatie: <https://jonas.github.io/tig/doc/manual.html>.

- Toon de reeks commits vanaf de huidige in omgekeerde chronologische volgorde:

`tig`

- Toon de geschiedenis van een specifieke branch:

`tig {{branch}}`

- Toon de geschiedenis van specifieke bestanden of mappen:

`tig {{pad1 pad2 ...}}`

- Toon het verschil tussen twee referenties (zoals branches of tags):

`tig {{basis_ref}}..{{vergeleken_ref}}`

- Blader interactief door `git blame` (druk op `<,>` om naar de ouder te springen):

`tig blame {{pad/naar/bestand}}`

- Toon commits van alle branches en stashes:

`tig --all`

- Begin in de stashweergave en toon alle opgeslagen stashes:

`tig stash`

- Toon de help in de TUI:

`<h>`
