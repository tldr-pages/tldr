# flatpak update

> Werk flatpak-applicaties en -runtimes bij.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-update>.

- Werk alle geïnstalleerde applicaties en runtimes bij (gebruik `-y` om alle vragen automatisch te bevestigen):

`flatpak update`

- Werk alleen een specifieke app bij:

`flatpak update {{com.example.app}}`

- Werk bij naar of downgrade naar een specifieke commit (zie ook flatpak remote-info en flatpak mask):

`flatpak update --commit {{COMMIT}} {{com.example.app}}`
