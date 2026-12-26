# jj log

> Toon de revisiegeschiedenis als graaf.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-log>.

- Toon de revisiegeschiedenis als graaf:

`jj log`

- Toon alleen de opgegeven revsets (bijv. `B::D`, `A..D`, `B|C|D`, enz.):

`jj log {{[-r|--revisions]}} {{revsets}}`

- Toon het log met een aangepaste sjabloon (bijv. de unieke commit-hashprefix van minstens 5 tekens en de auteur):

`jj log {{[-T|--template]}} 'commit_id.shortest(5) ++ " " ++ author'`
