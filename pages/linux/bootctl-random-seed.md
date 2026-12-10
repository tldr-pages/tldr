# bootctl random-seed

> Generate or refresh a random seed in the EFI System Partition (ESP) for `systemd-boot`.
> Also initializes a persistent system token in an EFI variable if not already set.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Generate or refresh the random seed in the default EFI System Partition:

`sudo bootctl random-seed`

- Generate or refresh the random seed in a specific EFI System Partition:

`sudo bootctl --esp-path={{/path/to/efi_system_partition}} random-seed`

- Skip initializing or updating the EFI system token variable:

`sudo bootctl --no-variables random-seed`
