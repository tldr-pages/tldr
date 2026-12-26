# npm token

> Beheer en genereer authenticatietokens voor de npm-registry.
> Meer informatie: <https://docs.npmjs.com/cli/npm-token/>.

- Maak een nieuw authenticatietoken aan:

`npm token create`

- Toon alle tokens die bij een account horen:

`npm token list`

- Verwijder een specifiek token via zijn token-ID:

`npm token revoke {{token_id}}`

- Maak een token met alleen-lezentoegang aan:

`npm token create --read-only`

- Maak een token met publicatietoegang aan:

`npm token create --publish`

- Configureer automatisch een npm-token in je globale `.npmrc`-bestand wanneer je inlogt:

`npm login`
