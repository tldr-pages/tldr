# aws sso

> Beheer toegang tot AWS-resources met Single Sign-On (SSO)-inloggegevens.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/sso/>.

- Start een SSO-sessie en ververs toegangstokens (vereist configuratie met `aws configure sso`):

`aws sso login`

- Beëindig de SSO-sessie en wis de gecachete toegangstokens:

`aws sso logout`

- Toon alle AWS-accounts waartoe de gebruiker toegang heeft:

`aws sso list-accounts --access-token {{token}}`

- Toon alle rollen waartoe de gebruiker toegang heeft voor een bepaald AWS-account:

`aws sso list-account-roles --account-id {{account}} --access-token {{token}}`

- Haal kortlopende inloggegevens op voor een specifiek account:

`aws sso get-role-credentials --account-id {{account}} --role-name {{rol}} --access-token {{token}}`
