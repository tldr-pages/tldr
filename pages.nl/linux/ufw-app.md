# ufw app

> Beheer `ufw`-toepassingsprofielen en de bijbehorende firewallregels.
> Toepassingsprofielen worden gedefinieerd in `/etc/ufw/applications.d/`.
> Meer informatie: <https://manned.org/ufw#head8>.

- Toon beschikbare toepassingsprofielen:

`sudo ufw app list`

- Toon informatie over een specifiek profiel of alle profielen:

`sudo ufw app info {{profielnaam|all}}`

- Sta verkeer toe of weiger het met een specifiek profiel:

`sudo ufw {{allow|deny}} "{{profielnaam}}"`

- Werk firewallregels bij voor een gewijzigd profiel of alle profielen:

`sudo ufw app update {{profielnaam|all}}`

- Werk een profiel bij en voeg nieuwe regels toe als die er niet zijn:

`sudo ufw app update --add-new "{{profielnaam}}"`

- Configureer het standaardgedrag van `update --add-new`:

`sudo ufw app default {{allow|deny|reject|skip}}`
