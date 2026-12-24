# flatpak ps

> Toon draaiende Flatpak-instanties.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-ps>.

- Toon draaiende instanties:

`flatpak ps`

- Toon de applicatie-ID en de proces-ID van de sandbox voor elke instantie:

`flatpak ps --columns application,child-pid`

- Toon de runtime en zijn branch naast elke applicatie-ID:

`flatpak ps --columns application,runtime,runtime-branch`

- Toon de beschikbare kolommen:

`flatpak ps --columns help`
