# nh home

> Beheer en configureer de omgeving per gebruiker met Nix.
> Herimplementatie van `home-manager`.
> Meer informatie: <https://github.com/nix-community/nh#usage>.

- Bouw en schakel over naar een opgegeven Home Manager-flakeconfiguratie:

`nh home switch {{pad/naar/flake}}`

- Werk alle flake-inputs van de opgegeven Home Manager-flakeconfiguratie bij en bouw deze:

`nh home build {{pad/naar/flake}} {{[-u|--update]}}`

- Laad een opgegeven Home Manager-flakeconfiguratie in de Nix REPL (Nix-evaluatieomgeving):

`nh home repl {{pad/naar/flake}}`
