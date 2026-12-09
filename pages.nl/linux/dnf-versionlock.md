# dnf versionlock

> Bescherm pakketten tegen updates naar nieuwere versies.
> Niet standaard onderdeel van `dnf`, maar ondersteund via `dnf-plugins-core`.
> Meer informatie: <https://dnf-plugins-core.readthedocs.io/en/latest/versionlock.html>.

- Toon de huidige versionlock-items:

`dnf versionlock`

- Voeg een versionlock toe voor alle beschikbare pakketten die overeenkomen met de specificatie:

`dnf versionlock add {{pakket}}`

- Voeg een uitsluiting (binnen versionlock) toe voor de beschikbare pakketten die overeenkomen met de specificatie:

`dnf versionlock exclude {{pakket}}`

- Verwijder alle overeenkomende versionlock-items:

`dnf versionlock delete {{pakket}}`

- Verwijder alle versionlock-items:

`dnf versionlock clear`
