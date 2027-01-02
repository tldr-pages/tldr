# aws dms

> Beheer AWS Database Migration Service (DMS) om databases van en naar AWS te migreren.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/dms/>.

- Maak een replicatie-instantie aan:

`aws dms create-replication-instance --replication-instance-identifier {{instance_id}} --replication-instance-class {{instance_class}}`

- Toon alle replicatie-instanties:

`aws dms describe-replication-instances`

- Maak een bron- of doelendpoint aan:

`aws dms create-endpoint --endpoint-identifier {{endpoint_id}} --endpoint-type {{source|target}} --engine-name {{engine_naam}}`

- Toon alle endpoints:

`aws dms describe-endpoints`

- Test de verbinding tussen een replicatie-instantie en een endpoint:

`aws dms test-connection --replication-instance-arn {{instance_arn}} --endpoint-arn {{endpoint_arn}}`

- Toon alle replicatietaken:

`aws dms describe-replication-tasks`

- Start een replicatietaak:

`aws dms start-replication-task --replication-task-arn {{taak_arn}} --start-replication-task-type {{start-replication|resume-processing|reload-target}}`

- Stop een replicatietaak:

`aws dms stop-replication-task --replication-task-arn {{taak_arn}}`
