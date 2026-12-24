# ng update

> Werk een Angular-werkruimte en de bijbehorende afhankelijkheden bij.
> Meer informatie: <https://angular.dev/cli/update>.

- Werk alle afhankelijkheden in de werkruimte bij:

`ng update`

- Werk een specifiek pakket bij:

`ng update {{pakket}}`

- Werk meerdere pakketten bij:

`ng update {{pakket1 pakket2 ...}}`

- Negeer niet-overeenkomende versies van peer-afhankelijkheden:

`ng update {{pakket}} --force`

- Sta bijwerken toe wanneer de repository gewijzigde of niet-gevolgde bestanden bevat:

`ng update {{pakket}} --allow-dirty`

- Werk bij naar prerelease-versies, inclusief bèta's en release candidates:

`ng update {{pakket}} --next`

- Toon extra details over interne bewerkingen:

`ng update {{pakket}} --verbose`
