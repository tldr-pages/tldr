# aws backup

> Uniforme back-upservice voor het beschermen van Amazon Web Services en de bijbehorende gegevens.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/backup/>.

- Toon de BackupPlan-details voor een specifieke BackupPlanId:

`aws backup get-backup-plan --backup-plan-id {{backup_plan_id}}`

- Maak een back-upplan aan met een specifieke naam en back-upregels:

`aws backup create-backup-plan --backup-plan {{plan}}`

- Verwijder een specifiek back-upplan:

`aws backup delete-backup-plan --backup-plan-id {{backup_plan_id}}`

- Toon alle actieve back-upplannen van het huidige account:

`aws backup list-backup-plans`

- Toon details over je rapporttaken:

`aws backup list-report-jobs`
