# systemctl log-target

> Toon of stel het logdoel van de systemd-manager in.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#log-target%20%5BTARGET%5D>.

- Toon het huidige logdoel van de systemd-manager:

`systemctl log-target`

- Stel het logdoel van de manager in:

`systemctl log-target {{journal-or-kmsg|journal|kmsg|console|syslog|null|auto}}`
