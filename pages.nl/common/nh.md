# nh

> Moderne hulpprogramma voor het Nix/NixOS-ecosysteem.
> Sommige subcommando's zoals `os`, `home`, `clean` en `search` hebben hun eigen documentatie.
> Meer informatie: <https://github.com/nix-community/nh#usage>.

- Bouw en schakel over naar een opgegeven NixOS-flakeconfiguratie:

`nh os switch {{pad/naar/flake}}`

- Bouw en schakel over naar een opgegeven Home Manager-flakeconfiguratie:

`nh home switch {{pad/naar/flake}}`

- Bouw en schakel over naar een nix-darwin-flakeconfiguratie:

`nh darwin switch {{pad/naar/flake}} {{[-H|--hostname]}} {{host}}`

- Verzamel alle garbage en gcroots uit de Nix store:

`nh clean all {{[-a|--ask]}}`

- Zoek een pakket in Nixpkgs:

`nh search {{naam}}`

- Genereer shell-aanvullingen voor een opgegeven shell:

`nh completions {{shell}}`
