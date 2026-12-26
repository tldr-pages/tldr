# aa-genprof

> Genereer AppArmor-beveiligingsprofielen door het gedrag van een programma te monitoren.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-genprof.8>.

- Begin met het genereren van een profiel voor een programma:

`sudo aa-genprof {{pad/naar/programma}}`

- Geef een aangepaste map voor profielen op:

`sudo aa-genprof {{[-d|--dir]}} /{{pad/naar/profielen}} {{pad/naar/programma}}`

- Geef een aangepast logbestand op voor het profileren:

`sudo aa-genprof {{[-f|--file]}} /{{pad/naar/logbestand}} {{pad/naar/programma}}`

- Toon help:

`aa-genprof {{[-h|--help]}}`
