# git bugreport

> Leg foutopsporingsinformatie van het systeem en de gebruiker vast en genereer een tekstbestand om een bug in Git te helpen rapporteren.
> Meer informatie: <https://git-scm.com/docs/git-bugreport>.

- Maak een nieuw bugrapportbestand aan in de huidige map:

`git bugreport`

- Maak een nieuw bugrapportbestand aan in de opgegeven map en maak deze aan als ze niet bestaat:

`git bugreport {{[-o|--output-directory]}} {{pad/naar/map}}`

- Maak een nieuw bugrapportbestand aan met het opgegeven bestandsnaamachtervoegsel in `strftime`-formaat:

`git bugreport {{[-s|--suffix]}} {{%m%d%y}}`
