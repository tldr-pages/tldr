# machinectl bind

> Bind mount a file or directory from the host into a running virtual machine or container.
> See also: `machinectl`, `machinectl copy-to`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>.

- Mount a host directory inside a running machine:

`sudo machinectl bind {{machine_name}} {{/path/on/host}} {{/path/in/machine}}`

- Mount a host directory read-only inside the machine:

`sudo machinectl bind --read-only {{machine_name}} {{/path/on/host}} {{/path/in/machine}}`

- Create the destination mount point if it does not exist:

`sudo machinectl bind --mkdir {{machine_name}} {{/path/on/host}} {{/path/in/machine}}`
