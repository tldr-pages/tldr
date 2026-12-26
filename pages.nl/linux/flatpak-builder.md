# flatpak-builder

> Help bij het bouwen van applicatie-afhankelijkheden.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html>.

- Bouw een Flatpak en exporteer deze naar een nieuwe repository:

`flatpak-builder {{pad/naar/buildmap}} {{pad/naar/manifest}}`

- Bouw een Flatpak en exporteer deze naar de opgegeven repository:

`flatpak-builder --repo {{repositorynaam}} {{pad/naar/buildmap}} {{pad/naar/manifest}}`

- Bouw een Flatpak en installeer deze lokaal:

`flatpak-builder --install {{pad/naar/buildmap}} {{pad/naar/manifest}}`

- Bouw en onderteken een Flatpak en exporteer deze naar de opgegeven repository:

`flatpak-builder --gpg-sign {{sleutel_id}} --repo {{repositorynaam}} {{pad/naar/manifest}}`

- Voer een shell uit binnen een applicatiesandbox zonder deze te installeren:

`flatpak-builder --run {{pad/naar/buildmap}} {{pad/naar/manifest}} {{sh}}`
