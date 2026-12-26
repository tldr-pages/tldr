# systemctl suspend

> Zet het systeem in de pauzestand.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#suspend>.

- Zet het systeem direct in de pauzestand:

`systemctl suspend`

- Plan een pauzestand na een vertraging van 5 minuten:

`sleep 300 && systemctl suspend`

- Zet het systeem in de pauzestand en daarna in hibernatie na een vertraging:

`systemctl hybrid-sleep`
