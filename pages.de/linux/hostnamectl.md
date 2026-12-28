# hostnamectl

> Zeigt den Hostnamen des Computers an oder legt ihn fest.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/hostnamectl.html>.

- Zeige den Hostnamen des Computers an:

`hostnamectl`

- Lege den Hostnamen des Computers fest:

`sudo hostnamectl set-hostname "{{hostname}}"`

- Lege einen lesbaren (Pretty-)Hostnamen für den Computer fest:

`sudo hostnamectl set-hostname --static "{{hostname.example.com}}" && sudo hostnamectl set-hostname --pretty "{{hostname}}"`

- Setze den Hostnamen auf seinen Standardwert zurück:

`sudo hostnamectl set-hostname --pretty ""`
