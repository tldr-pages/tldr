# flatpak run

> Voer flatpak-applicaties en -runtimes uit.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-run>.

- Voer een geïnstalleerde applicatie uit:

`flatpak run {{com.example.app}}`

- Voer een geïnstalleerde applicatie uit vanaf een specifieke branch, bijv. stable, beta, master:

`flatpak run --branch={{stable|beta|master|...}} {{com.example.app}}`

- Voer een interactieve shell uit binnen een flatpak:

`flatpak run --command={{sh}} {{com.example.app}}`

- Voer een geïnstalleerde applicatie uit met een specifieke runtimeversie:

`flatpak run --runtime-version={{24.08|master|stable|...}} {{com.example.app}}`

- Voer een geïnstalleerde applicatie uit met een andere runtime (maar hetzelfde versienummer):

`flatpak run --runtime={{org.freedesktop.Sdk}} {{com.example.app}}`
