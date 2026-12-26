# kaggle competitions

> Beheer Kaggle-competities.
> Meer informatie: <https://github.com/Kaggle/kaggle-api/blob/main/docs/README.md#competitions>.

- Toon alle competities:

`kaggle {{[c|competitions]}} list`

- Download competitiedata:

`kaggle {{[c|competitions]}} download {{competitie_naam}}`

- Download een specifiek bestand:

`kaggle {{[c|competitions]}} download {{competitie_naam}} {{[-f|--file]}} {{bestand}}`

- Dien bestanden in bij een competitie:

`kaggle {{[c|competitions]}} submit {{competitie_naam}} {{[-f|--file]}} {{pad/naar/bestand}} {{[-m|--message]}} "{{bericht}}"`

- Toon of download het klassement:

`kaggle {{[c|competitions]}} leaderboard {{competitie_naam}} {{--show|--download}}`

- Bekijk inzendingen:

`kaggle {{[c|competitions]}} submissions {{competitie_naam}}`
