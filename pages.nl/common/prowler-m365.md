# prowler m365

> Beoordeel beveiligingsconfiguraties en best practices voor Microsoft 365 (M365).
> Zie ook: `prowler aws`, `prowler azure`, `prowler gcp`, `prowler kubernetes`, `prowler github`.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer Prowler uit met gecombineerde service principal- en gebruikersgegevens:

`prowler m365 --env-auth`

- Authenticeer met een service principal:

`prowler m365 --sp-env-auth`

- Authenticeer met de Azure CLI:

`prowler m365 --az-cli-auth`

- Authenticeer met een browser en geef de tenant-ID op:

`prowler m365 --browser-auth --tenant-id "{{XXXXXXXX}}"`

- Voer een specifieke Microsoft 365-controle uit:

`prowler m365 {{[-c|--checks]}} {{etcd_enm365_onedrive_sharing_enabledcryption}}`

- Sluit specifieke controles uit:

`prowler m365 {{[-e|--excluded-checks]}} {{m365_onedrive_sharing_enabled}}`
