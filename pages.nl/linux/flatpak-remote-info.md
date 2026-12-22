# flatpak remote-info

> Toon informatie over een applicatie of runtime in een remote.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-info>.

- Toon informatie over een flatpak:

`flatpak remote-info {{remotenaam}} {{com.example.app}}`

- Toon een log van eerdere versies in een remote:

`flatpak remote-info --log {{remotenaam}} {{com.example.app}}`

- Toon informatie over de specifieke commit in plaats van de nieuwste versie:

`flatpak remote-info --commit {{COMMIT}} {{remotenaam}} {{com.example.app}}`
