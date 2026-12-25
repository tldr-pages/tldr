# systemd-ac-power

> Meld of de computer op een externe stroombron is aangesloten.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-ac-power.html>.

- Controleer stil en geef statuscode 0 terug bij netstroom, en anders een code ongelijk aan nul:

`systemd-ac-power`

- Schrijf daarnaast `yes` of `no` naar `stdout`:

`systemd-ac-power {{[-v|--verbose]}}`
