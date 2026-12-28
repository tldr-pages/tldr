# systemctl suspend-then-hibernate

> Zet het systeem in de pauzestand en zet het na een periode van inactiviteit automatisch in hibernatie.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#suspend-then-hibernate>.

- Zet het systeem in de pauzestand en in hibernatie na de ingestelde vertraging:

`systemctl suspend-then-hibernate`

- Forceer suspend-then-hibernate (omzeil inhibitor-vergrendelingen):

`systemctl suspend-then-hibernate {{[-f|--force]}}`
