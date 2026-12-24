# prowler github

> Beoordeel best practices voor de beveiliging van GitHub-accounts, -repositories en -organisaties.
> Zie ook: `prowler aws`, `prowler azure`, `prowler gcp`, `prowler kubernetes`, `prowler m365`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer alle standaard GitHub-beveiligingscontroles uit:

`prowler github`

- Authenticeer met een GitHub Personal Access Token:

`prowler github --personal-access-token {{pat}}`

- Authenticeer met een GitHub OAuth App Token:

`prowler github --oauth-app-token {{oauth_token}}`

- Authenticeer met een GitHub App-ID en privésleutel:

`prowler github --github-app-id {{app_id}} --github-app-key {{app_sleutel}}`
