# prowler aws

> Beoordeel best practices voor AWS-beveiliging, voer audits en compliancecontroles uit en genereer rapporten.
> Zie ook: `prowler azure`, `prowler gcp`, `prowler kubernetes`, `prowler m365`, `prowler github`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer de standaardset controles uit op het AWS-account:

`prowler aws`

- Gebruik een aangepast AWS-profiel en filter de gecontroleerde regio's:

`prowler aws {{[-p|--profile]}} {{aangepast_profiel}} {{[-f|--filter-region]}} {{us-east-1 eu-south-2 ...}}`

- Voer controles uit voor geselecteerde AWS-services:

`prowler aws {{[-s|--services]}} {{s3|ec2|...}}`

- Voer een specifieke AWS-controle uit:

`prowler aws {{[-c|--checks]}} {{s3_bucket_public_access}}`

- Sluit specifieke controles of services uit:

`prowler aws {{[-e|--excluded-checks]}} {{s3_bucket_public_access}} --exclude-services {{s3|ec2|...}}`
