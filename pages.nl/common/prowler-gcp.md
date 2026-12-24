# prowler gcp

> Beoordeel best practices voor Google Cloud Platform (GCP)-beveiliging, voer audits en compliancecontroles uit.
> Zie ook: `prowler aws`, `prowler azure`, `prowler kubernetes`, `prowler m365`, `prowler github`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer de standaardset controles uit op alle toegankelijke GCP-projecten met de standaard gebruikersgegevens:

`prowler gcp`

- Authenticeer met een inloggegevensbestand van een serviceaccount:

`prowler gcp --credentials-file {{pad/naar/credentials.json}}`

- Scan specifieke GCP-projecten op ID:

`prowler gcp --project-ids {{project_id1 project_id2 ...}}`

- Voer controles uit voor geselecteerde GCP-services:

`prowler gcp {{[-s|--services]}} {{iam|compute|...}}`

- Voer een specifieke GCP-controle uit:

`prowler gcp {{[-c|--checks]}} {{gcp_storage_bucket_logging_enabled}}`

- Sluit specifieke controles of services uit:

`prowler gcp {{[-e|--excluded-checks]}} {{gcp_storage_bucket_logging_enabled}} --exclude-services {{iam|compute|...}}`
