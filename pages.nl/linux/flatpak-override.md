# flatpak override

> Overschrijf de runtimerechten van Flatpak-applicaties.
> Opmerking: zonder `--user` wordt de standaard systeembrede installatie gewijzigd. Zonder applicatie geldt de overschrijving voor alle applicaties.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-override>.

- Toon de overschrijvingen van een applicatie:

`flatpak override --show {{com.example.app}}`

- Geef een applicatie toegang tot een locatie in het bestandssysteem:

`flatpak override --filesystem {{home|host|xdg-download|pad/naar/map}} {{com.example.app}}`

- Geef een applicatie alleen-lezentoegang tot een map:

`flatpak override --filesystem {{pad/naar/map}}:ro {{com.example.app}}`

- Stop met het delen van het netwerk met een applicatie:

`flatpak override --unshare network {{com.example.app}}`

- Stel een omgevingsvariabele in voor een applicatie:

`flatpak override --env {{VARIABELE}}={{waarde}} {{com.example.app}}`

- Pas een overschrijving alleen toe voor de huidige gebruiker:

`flatpak override {{[-u|--user]}} --nosocket {{wayland}} {{com.example.app}}`

- Verwijder alle overschrijvingen van een applicatie:

`flatpak override --reset {{com.example.app}}`
