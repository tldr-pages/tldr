# git svn

> Tweerichtingsverkeer tussen een Subversion-repository en Git.
> Meer informatie: <https://git-scm.com/docs/git-svn>.

- Kloon een SVN-repository:

`git svn clone {{https://example.com/subversion_repo}} {{pad/naar/lokale_map}}`

- Kloon een SVN-repository vanaf een opgegeven revisienummer:

`git svn clone {{[-r|--revision]}} {{1234}}:HEAD {{https://svn.example.net/subversion/repo}} {{pad/naar/lokale_map}}`

- Werk de lokale kloon bij vanuit de externe SVN-repository:

`git svn rebase`

- Haal updates op van de externe SVN-repository zonder de Git-`HEAD` te wijzigen:

`git svn fetch`

- Commit terug naar de SVN-repository:

`git svn commit`
