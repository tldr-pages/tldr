# xdg-user-dirs-update

> Werk XDG-gebruikersmappen bij.
> Zie ook: `xdg-user-dir`.
> Meer informatie: <https://manned.org/xdg-user-dirs-update>.

- Wijzig de DESKTOP-map van XDG naar de opgegeven map:

`xdg-user-dirs-update --set DESKTOP "/{{pad/naar/map}}"`

- Maak ontbrekende mappen aan:

`xdg-user-dirs-update --force`

- Schrijf het resultaat naar het opgegeven bestand in plaats van naar het bestand `user-dirs.dirs`:

`xdg-user-dirs-update --dummy-output "{{pad/naar/uitvoerbestand}}" --set {{xdg_gebruikersmap}} "/{{pad/naar/map}}"`
