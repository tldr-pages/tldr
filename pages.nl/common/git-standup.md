# git standup

> Bekijk commits van een opgegeven gebruiker.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-standup>.

- Toon de commits van een opgegeven auteur van de afgelopen 10 dagen:

`git standup -a {{name|email}} -d 10`

- Toon de commits van een opgegeven auteur van de afgelopen 10 dagen en of ze met GPG zijn ondertekend:

`git standup -a {{name|email}} -d 10 -g`

- Toon alle commits van alle bijdragers van de afgelopen 10 dagen:

`git standup -a all -d 10`

- Toon de help:

`git standup -h`
