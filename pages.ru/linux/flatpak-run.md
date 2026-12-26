# flatpak run

> Запускать Flatpak-приложения и среды выполнения.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-run>.

- Запустить установленное приложение:

`flatpak run {{com.example.app}}`

- Запустить установленное приложение из определённой ветки, например stable, beta, master:

`flatpak run --branch={{stable|beta|master|...}} {{com.example.app}}`

- Запустить интерактивную оболочку внутри Flatpak-приложения:

`flatpak run --command={{sh}} {{com.example.app}}`

- Запустить установленное приложение с определённой версией среды выполнения:

`flatpak run --runtime-version={{24.08|master|stable|...}} {{com.example.app}}`

- Запустить установленное приложение с другой средой выполнения (но тем же номером версии):

`flatpak run --runtime={{org.freedesktop.Sdk}} {{com.example.app}}`
