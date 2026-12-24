# apptainer cache

> Beheer de lokale Apptainer-cache.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_cache.html>.

- Toon alle gecachete containerimages:

`apptainer cache list`

- Toon gecachete containerimages met gedetailleerde informatie:

`apptainer cache list {{[-v|--verbose]}}`

- Toon alleen een specifiek cachetype:

`apptainer cache list {{[-T|--type]}} {{library|oci|shub|blob|...}}`

- Wis de volledige cache:

`apptainer cache clean`

- Wis alleen een specifiek cachetype:

`apptainer cache clean {{[-T|--type]}} {{library|oci|shub|blob|...}}`

- Wis cache-items die ouder zijn dan een bepaald aantal dagen:

`apptainer cache clean {{[-D|--days]}} {{dagen}}`

- Simuleer het wissen van de cache en toon wat er verwijderd zou worden:

`apptainer cache clean {{[-n|--dry-run]}}`

- Forceer het wissen zonder bevestiging:

`apptainer cache clean {{[-f|--force]}}`
