# jj file track

> Begin met het volgen van opgegeven paden in de werkkopie van een `jj`-repository.
> Zie ook: `jj file untrack`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-file-track>.

- Volg alle niet-gevolgde bestanden in de werkkopie:

`jj file track`

- Volg een specifiek bestand of een specifieke map:

`jj file track {{pad/naar/bestand_of_map}}`

- Volg meerdere paden:

`jj file track {{pad/naar/bestand1 pad/naar/map2 ...}}`

- Volg paden, ook als ze genegeerd worden of de maximale bestandsgrootte overschrijden:

`jj file track --include-ignored {{pad/naar/bestand_of_map}}`
