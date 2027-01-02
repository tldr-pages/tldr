# git verify-tag

> Controleer de GPG-verificatie van tags.
> Als een tag niet is ondertekend, treedt er een fout op.
> Meer informatie: <https://git-scm.com/docs/git-verify-tag>.

- Controleer tags op een GPG-handtekening:

`git verify-tag {{tag1 optionele_tag2 ...}}`

- Controleer tags op een GPG-handtekening en toon details van elke tag:

`git verify-tag {{tag1 optionele_tag2 ...}} {{[-v|--verbose]}}`

- Controleer tags op een GPG-handtekening en toon de ruwe details:

`git verify-tag {{tag1 optionele_tag2 ...}} --raw`
