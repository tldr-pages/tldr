# aws rds

> Gebruik AWS Relational Database Service, een webservice voor het opzetten, beheren en schalen van relationele databases.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/rds/>.

- Toon de help voor een specifiek RDS-subcommando:

`aws rds {{subcommand}} help`

- Stop een instantie:

`aws rds stop-db-instance --db-instance-identifier {{instance_identifier}}`

- Start een instantie:

`aws rds start-db-instance --db-instance-identifier {{instance_identifier}}`

- Wijzig een RDS-instantie:

`aws rds modify-db-instance --db-instance-identifier {{instance_identifier}} {{parameters}} --apply-immediately`

- Pas updates toe op een RDS-instantie:

`aws rds apply-pending-maintenance-action --resource-identifier {{database_arn}} --apply-action {{system-update}} --opt-in-type {{onmiddellijk}}`

- Wijzig een instantie-identifier:

`aws rds modify-db-instance --db-instance-identifier {{oude_instance_identifier}} --new-db-instance-identifier {{nieuwe_instance_identifier}}`

- Herstart een instantie:

`aws rds reboot-db-instance --db-instance-identifier {{instance_identifier}}`

- Verwijder een instantie:

`aws rds delete-db-instance --db-instance-identifier {{instance_identifier}} --final-db-snapshot-identifier {{snapshot_identifier}} --delete-automated-backups`
