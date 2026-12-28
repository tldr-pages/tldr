# systemd-inhibit

> Verbied het systeem om bepaalde energiestatussen in te gaan.
> Inhibitor-vergrendelingen kunnen worden gebruikt om verzoeken voor slaapstand en afsluiten, en automatische inactiviteitsafhandeling, te blokkeren of uit te stellen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-inhibit.html>.

- Toon alle actieve inhibitor-vergrendelingen en de redenen waarom ze zijn aangemaakt:

`systemd-inhibit`

- Blokkeer het afsluiten van het systeem voor een opgegeven aantal seconden met het commando `sleep`:

`systemd-inhibit --what shutdown sleep {{5}}`

- Voorkom dat het systeem in slaapstand gaat of inactief wordt totdat de download is voltooid:

`systemd-inhibit --what sleep:idle wget {{https://example.com/file}}`

- Negeer de schakelaar voor het sluiten van het deksel totdat het script stopt:

`systemd-inhibit --what sleep:handle-lid-switch {{pad/naar/script}}`

- Negeer het indrukken van de aan/uit-knop terwijl het commando draait:

`systemd-inhibit --what handle-power-key {{commando}}`

- Beschrijf wie de inhibitor heeft aangemaakt en waarom (standaard: het commando en zijn argumenten voor `--who` en `Unknown reason` voor `--why`):

`systemd-inhibit --who {{$USER}} --why {{reden}} --what {{bewerking}} {{commando}}`
