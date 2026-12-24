# systemctl kexec

> Herstart het systeem via kexec.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#kexec>.

- Herstart snel met kexec (als de kernel vooraf is geladen):

`systemctl kexec`

- Forceer een normale herstart, ook als kexec beschikbaar is:

`systemctl kexec {{[-f|--force]}}`
