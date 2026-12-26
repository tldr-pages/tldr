# prowler azure

> Beoordeel best practices voor Azure-beveiliging, voer audits en compliancecontroles uit en genereer rapporten.
> Zie ook: `prowler aws`, `prowler gcp`, `prowler kubernetes`, `prowler m365`, `prowler github`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer de standaardset controles uit op het huidige Azure-account met Azure CLI-authenticatie:

`prowler azure --az-cli-auth`

- Voer controles uit voor specifieke Azure-abonnementen:

`prowler azure --az-cli-auth --subscription-ids {{abonnement_id1 abonnement_id2 ...}}`

- Authenticeer met een service principal via omgevingsvariabelen:

`prowler azure --sp-env-auth`

- Authenticeer met browserlogin en geef een tenant-ID op:

`prowler azure --browser-auth --tenant-id "{{XXXXXXXX}}"`

- Authenticeer met een managed identity (bijv. voor een Azure-VM):

`prowler azure --managed-identity-auth`

- Voer controles uit voor geselecteerde Azure-services:

`prowler azure {{[-s|--services]}} {{defender|iam|...}}`

- Voer een specifieke Azure-controle uit:

`prowler azure {{[-c|--checks]}} {{storage_blob_public_access_level_is_disabled}}`

- Sluit specifieke controles of services uit:

`prowler azure {{[-e|--excluded-checks]}} {{storage_blob_public_access_level_is_disabled}} --exclude-services {{defender|iam|...}}`
