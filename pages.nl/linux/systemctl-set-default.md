# systemctl set-default

> Maak een symlink van de alias `default.target` naar de opgegeven target-eenheid.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#set-default%20TARGET>.

- Stel de standaard opstartmodus van `systemd` in:

`systemctl set-default {{doelnaam.target}}`

- Laat `systemd` standaard opstarten in de GUI-modus:

`systemctl set-default graphical.target`

- Laat `systemd` standaard opstarten in de CLI-modus:

`systemctl set-default multi-user.target`
