# steamcl-install

> Install the SteamOS EFI chainloader on the EFI System Partition and create an EFI boot entry if needed.
> More information: <https://gitlab.com/users/evlaV/projects>.

- Install or update the chainloader on the current system:

`sudo steamcl-install`

- Enable verbose logging in the chainloader:

`sudo steamcl-install --flags verbose`

- Restrict the chainloader to stage 2 bootloaders installed on the same medium:

`sudo steamcl-install --flags restricted`

- Also install the chainloader at the removable media fallback path:

`sudo steamcl-install --force-extra-removable`

- Skip EFI boot entry operations, for example when building an image:

`sudo steamcl-install --no-efi`
