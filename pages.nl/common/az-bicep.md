# az bicep

> Bicep CLI-commandogroep.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/bicep>.

- Installeer de Bicep CLI:

`az bicep install`

- Bouw een Bicep-bestand:

`az bicep build {{[-f|--file]}} {{pad/naar/bestand.bicep}}`

- Probeer een ARM-sjabloonbestand te decompileren naar een Bicep-bestand:

`az bicep decompile {{[-f|--file]}} {{pad/naar/sjabloonbestand.json}}`

- Upgrade de Bicep CLI naar de nieuwste versie:

`az bicep upgrade`

- Toon de geïnstalleerde versie van de Bicep CLI:

`az bicep version`

- Toon alle beschikbare versies van de Bicep CLI:

`az bicep list-versions`

- Verwijder de Bicep CLI:

`az bicep uninstall`
