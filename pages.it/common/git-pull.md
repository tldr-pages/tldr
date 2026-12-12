# git pull

> Scarica un ramo da un repository remoto e uniscilo (merge) al repository locale.
> Maggiori informazioni: <https://git-scm.com/docs/git-pull>.

- Scarica le modifiche dal repository remoto predefinito e avvia un'unione:

`git pull`

- Scarica le modifiche dal repository remoto predefinito e riapplica (rebase) i commit locali sopra di esse:

`git pull {{[-r|--rebase]}}`

- Scarica le modifiche da uno specifico repository remoto:

`git pull {{nome_repository_remoto}}`

- Scarica le modifiche da un dato repository remoto e ramo, poi uniscile in `HEAD`:

`git pull {{nome_repository_remoto}} {{ramo}}`
