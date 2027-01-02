# git instaweb

> Hulpmiddel om een GitWeb-server te starten.
> Meer informatie: <https://git-scm.com/docs/git-instaweb>.

- Start een GitWeb-server voor de huidige Git-repository:

`git instaweb --start`

- Luister alleen op localhost:

`git instaweb --start {{[-l|--local]}}`

- Luister op een specifieke poort:

`git instaweb --start {{[-p|--port]}} {{1234}}`

- Gebruik een opgegeven HTTP-daemon:

`git instaweb --start {{[-d|--httpd]}} {{lighttpd|apache2|mongoose|plackup|webrick}}`

- Start ook automatisch een webbrowser:

`git instaweb --start {{[-b|--browser]}}`

- Stop de momenteel draaiende GitWeb-server:

`git instaweb --stop`

- Herstart de momenteel draaiende GitWeb-server:

`git instaweb --restart`
