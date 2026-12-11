# nh os

> Herconfigureer of debug een NixOS-machine.
> Meer informatie: <https://github.com/nix-community/nh#usage>.

- Bouw en schakel over naar een opgegeven NixOS-flakeconfiguratie:

`nh os switch {{pad/naar/flake}}`

- Werk alle flake-inputs van de opgegeven NixOS-flakeconfiguratie bij, bouw deze en maak er de standaard bootoptie van:

`nh os boot {{pad/naar/flake}} {{[-u|--update]}}`

- Bouw en activeer een specialisatie van een opgegeven NixOS-flakeconfiguratie:

`nh os test {{pad/naar/flake}} {{[-s|--specialisation]}} {{specialisatie}}`

- Bouw een opgegeven host van een NixOS-flakeconfiguratie en maak in de huidige map een symlink naar het resultaat uit de Nix store:

`nh os build-vm {{pad/naar/flake}} {{[-H|--hostname]}} {{host}}`

- Laad een opgegeven NixOS-flakeconfiguratie in de Nix REPL (Nix-evaluatieomgeving):

`nh os repl {{pad/naar/flake}}`

- Toon alle beschikbare generaties van het profielpad:

`nh os info`

- Draai terug naar een opgegeven generatie:

`nh os rollback {{[-t|-to]}} {{generatie}}`
