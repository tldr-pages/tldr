# terraform force-unlock

> Manually remove a stuck Terraform state lock without modifying infrastructure.
> More information: <https://developer.hashicorp.com/terraform/cli/commands/force-unlock>.

- Unlock a state using the lock ID shown in the lock error message:

`terraform force-unlock {{lock_id}}`

- Unlock a state without prompting for confirmation:

`terraform force-unlock -force {{lock_id}}`
