# aws dms

> Manage AWS Database Migration Service (DMS) to migrate databases to and from AWS.
> More information: <https://docs.aws.amazon.com/cli/latest/reference/dms/>.

- Create a replication instance:

`aws dms create-replication-instance --replication-instance-identifier {{instance_id}} --replication-instance-class {{instance_class}}`

- List all replication instances:

`aws dms describe-replication-instances`

- Create a source or target endpoint:

`aws dms create-endpoint --endpoint-identifier {{endpoint_id}} --endpoint-type {{source|target}} --engine-name {{engine_name}}`

- List all endpoints:

`aws dms describe-endpoints`

- Test the connection between a replication instance and an endpoint:

`aws dms test-connection --replication-instance-arn {{instance_arn}} --endpoint-arn {{endpoint_arn}}`

- List all replication tasks:

`aws dms describe-replication-tasks`

- Start a replication task:

`aws dms start-replication-task --replication-task-arn {{task_arn}} --start-replication-task-type {{start-replication|resume-processing|reload-target}}`

- Stop a replication task:

`aws dms stop-replication-task --replication-task-arn {{task_arn}}`
