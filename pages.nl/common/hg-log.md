# hg log

> Toon de revisiegeschiedenis van de repository.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/log>.

- Toon de volledige revisiegeschiedenis van de repository:

`hg log`

- Toon de revisiegeschiedenis met een ASCII-graaf:

`hg log {{[-G|--graph]}}`

- Toon de revisiegeschiedenis met bestandsnamen die overeenkomen met een opgegeven patroon:

`hg log {{[-I|--include]}} {{patroon}}`

- Toon de revisiegeschiedenis, zonder bestandsnamen die overeenkomen met een opgegeven patroon:

`hg log {{[-X|--exclude]}} {{patroon}}`

- Toon de loginformatie van een specifieke revisie:

`hg log {{[-r|--rev]}} {{revisie}}`

- Toon de revisiegeschiedenis van een specifieke branch:

`hg log {{[-b|--branch]}} {{branch}}`

- Toon de revisiegeschiedenis van een specifieke datum:

`hg log {{[-d|--date]}} {{datum}}`

- Toon revisies die door een specifieke gebruiker zijn gecommit:

`hg log {{[-u|--user]}} {{gebruiker}}`
