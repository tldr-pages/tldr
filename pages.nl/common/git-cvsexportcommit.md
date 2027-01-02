# git cvsexportcommit

> Exporteer een enkele `Git`-commit naar een CVS-checkout.
> Meer informatie: <https://git-scm.com/docs/git-cvsexportcommit>.

- Voeg een specifieke patch samen in CVS:

`git cvsexportcommit -v -c -w {{pad/naar/cvs_checkout_van_project}} {{commit_sha1}}`
