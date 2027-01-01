# git verify-commit

> Controleer de GPG-verificatie van commits.
> Als geen enkele commit geverifieerd is, wordt niets getoond, ongeacht de opgegeven opties.
> Meer informatie: <https://git-scm.com/docs/git-verify-commit>.

- Controleer commits op een GPG-handtekening:

`git verify-commit {{commit_hash1 optionele_commit_hash2 ...}}`

- Controleer commits op een GPG-handtekening en toon details van elke commit:

`git verify-commit {{commit_hash1 optionele_commit_hash2 ...}} {{[-v|--verbose]}}`

- Controleer commits op een GPG-handtekening en toon de ruwe details:

`git verify-commit {{commit_hash1 optionele_commit_hash2 ...}} --raw`
