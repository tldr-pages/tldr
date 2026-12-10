# aa-mergeprof

> Voeg AppArmor-beveiligingsprofielbestanden samen in de profielmap.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-mergeprof.8>.

- Voeg een of meer profielbestanden samen in de standaardprofielmap:

`sudo aa-mergeprof {{bestand1 bestand2 ...}}`

- Voeg profielbestanden samen in een specifieke map:

`sudo aa-mergeprof {{[-d|--dir]}} /{{pad/naar/profielen}} {{bestand1 bestand2 ...}}`

- Toon help:

`aa-mergeprof {{[-h|--help]}}`
