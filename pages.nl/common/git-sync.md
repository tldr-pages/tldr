# git sync

> Synchroniseer lokale branches met externe branches.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-sync>.

- Synchroniseer de huidige lokale branch met zijn externe branch:

`git sync`

- Synchroniseer de huidige lokale branch met de externe main-branch:

`git sync origin main`

- Synchroniseer zonder niet-gevolgde bestanden op te schonen:

`git sync {{[-s|--soft]}} {{externe_naam}} {{branch_naam}}`
