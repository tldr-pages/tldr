# npm profile

> Beheer het npm-profiel en gerelateerde instellingen.
> Opmerking: dit commando kent geen werkruimtes.
> Meer informatie: <https://docs.npmjs.com/cli/npm-profile/>.

- Bekijk de details van het npm-profiel:

`npm profile get`

- Bekijk een specifieke eigenschap van het profiel:

`npm profile get {{eigenschap}}`

- Stel een profieleigenschap in of werk deze bij:

`npm profile set {{eigenschap}} {{waarde}}`

- Stel het openbare e-mailadres in:

`npm profile set email {{e-mailadres}}`

- Stel de openbare naam in:

`npm profile set fullname {{naam}}`

- Stel interactief een nieuw wachtwoord in:

`npm profile set password`

- Schakel tweestapsverificatie (2FA) in (standaard `auth-and-writes`):

`npm profile enable-2fa {{auth-only|auth-and-writes}}`

- Schakel tweestapsverificatie (2FA) uit:

`npm profile disable-2fa`
