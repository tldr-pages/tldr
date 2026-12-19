# docker login

> Log in bij een Docker-registry.
> Meer informatie: <https://docs.docker.com/reference/cli/docker/login/>.

- Log interactief in bij een registry:

`docker login`

- Log in bij een registry met een specifieke gebruikersnaam (om het wachtwoord wordt gevraagd):

`docker login {{[-u|--username]}} {{gebruikersnaam}}`

- Log in bij een registry met gebruikersnaam en wachtwoord:

`docker login {{[-u|--username]}} {{gebruikersnaam}} {{[-p|--password]}} {{wachtwoord}} {{server}}`

- Log in bij een registry met het wachtwoord van `stdin`:

`echo "{{wachtwoord}}" | docker login {{[-u|--username]}} {{gebruikersnaam}} --password-stdin`
