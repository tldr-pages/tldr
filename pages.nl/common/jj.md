# jj

> Jujutsu, een versiebeheersysteem.
> Sommige subcommando's, zoals `log`, `describe`, `new`, `git`, enz., hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/>.

- Werk de beschrijving bij van de revisies die door de opgegeven revsets zijn aangegeven (bijv. `B::D`, `A..D`, `B|C|D`, enz.):

`jj {{[desc|describe]}} {{[-m|--message]}} "{{bericht}}" {{[-r|--revision]}} {{revsets}}`

- Maak een nieuwe commit/revisie aan bovenop een opgegeven revisie:

`jj new {{revset}}`

- Maak een nieuwe merge-commit aan bovenop meerdere revisies:

`jj new {{revset1 revset2 ...}}`

- Werk de werkkopie bij zodat deze naar een revisie wijst:

`jj edit {{revset}}`

- Maak het vorige commando ongedaan (dat zelf ook `undo` kan zijn geweest):

`jj undo`

- Voer een jj-subcommando uit zonder een snapshot van de werkkopie te maken:

`jj --ignore-working-copy {{subcommando}}`

- Voer een jj-subcommando uit op een operatie:

`jj {{[--at-op|--at-operation]}} {{operatie}} {{subcommando}}`

- Toon de help voor een specifiek subcommando (zoals `new`, `commit`, `desc`, enz.):

`jj help {{subcommando}}`
