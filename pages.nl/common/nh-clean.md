# nh clean

> Ruim Nix-profielen op en verwijder ongebruikte en onbereikbare Nix store-paden.
> Generaties kunnen worden getoond met `nix-env --list-generations` of `nh os info`.
> Meer informatie: <https://github.com/nix-community/nh#usage>.

- Vraag om bevestiging van het opruimplan, ruim alle profielen op en verzamel garbage:

`nh clean all {{[-a|--ask]}}`

- Bewaar een opgegeven aantal van de meest recente profielen van de huidige gebruiker en ruim de overige profielen op:

`nh clean user {{[-k|--keep]}} {{aantal}}`

- Ruim een specifiek profiel op en verzamel garbage:

`nh clean profile {{pad/naar/profiel}}`
