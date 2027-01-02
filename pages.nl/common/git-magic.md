# git magic

> Automatiseer add-, commit- en push-routines.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-magic>.

- Commit wijzigingen met een gegenereerd bericht:

`git magic`

- Voeg niet-gevolgde bestanden toe ([a]dd) en commit wijzigingen met een gegenereerd bericht:

`git magic -a`

- Commit wijzigingen met een eigen bericht ([m]essage):

`git magic -m "{{eigen_commitbericht}}"`

- Bewerk ([e]dit) het commitbericht voordat je commit:

`git magic -em "{{eigen_commitbericht}}"`

- Commit wijzigingen en push ([p]ush) naar de remote:

`git magic -p`

- Commit wijzigingen met een geforceerde ([f]orce) push ([p]ush) naar de remote:

`git magic -fp`
