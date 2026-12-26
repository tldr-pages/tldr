# machinectl

> Control the systemd machine manager.
> Execute operations on virtual machines, containers, and images.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Start a machine as a service using `systemd-nspawn`:

`sudo machinectl start {{machine_name}}`

- Stop a running machine:

`sudo machinectl stop {{machine_name}}`

- Display a list of running machines:

`machinectl list`

- List locally installed container and virtual machine images:

`machinectl list-images`

- Display the status and recent logs of a machine:

`machinectl status {{machine_name}}`

- Display a machine's properties as key-value pairs:

`machinectl show {{machine_name}}`

- Open an interactive shell inside the machine:

`sudo machinectl shell {{machine_name}}`
