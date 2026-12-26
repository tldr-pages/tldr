# flatpak pin

> Pin runtimes zodat ze niet automatisch worden verwijderd wanneer ze ongebruikt raken.
> Zie ook: `flatpak`, `flatpak uninstall`.
> Meer informatie: <https://manned.org/flatpak-pin>.

- Toon vastgepinde patronen:

`flatpak pin`

- Pin runtimes die overeenkomen met een patroon:

`flatpak pin {{org.freedesktop.Platform//24.08}}`

- Pin een runtime in de installatie van de huidige gebruiker:

`flatpak pin {{[-u|--user]}} {{org.freedesktop.Platform//24.08}}`

- Verwijder een pin (het patroon moet exact overeenkomen met wat `flatpak pin` toont):

`flatpak pin --remove {{org.freedesktop.Platform//24.08}}`
