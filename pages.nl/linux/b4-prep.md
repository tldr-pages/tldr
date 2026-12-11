# b4 prep

> Bereid een nieuwe patchserie voor om in te dienen bij een mailinglijst.
> Meer informatie: <https://b4.docs.kernel.org/en/latest/contributor/prep.html>.

- Start een nieuwe patchserie-branch die vanaf een specifiek punt is afgesplitst:

`b4 prep {{[-n|--new]}} {{serienaam}} {{[-f|--fork-point]}} {{vertakpunt}}`

- Bewerk de begeleidende brief (cover letter) van de huidige serie:

`b4 prep --edit-cover`

- Vul de begeleidende brief automatisch met ontvangers uit commit-trailers en maintainer-bestanden:

`b4 prep {{[-c|--auto-to-cc]}}`

- Voer lokale controles (bijv. `checkpatch.pl`) uit op de serie:

`b4 prep --check`

- Registreer een bestaande branch als door b4-prep beheerde branch:

`b4 prep {{[-e|--enroll]}} {{basisbranch}}`

- Archiveer en ruim een verouderde door prep beheerde branch op:

`b4 prep --cleanup {{branchnaam}}`
