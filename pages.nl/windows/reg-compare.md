# reg compare

> Vergelijk sleutels en hun waarden in het register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-compare>.

- Vergelijk alle waarden onder een specifieke sleutel met een andere sleutel:

`reg compare {{sleutelnaam1}} {{sleutelnaam2}}`

- Vergelijk een specifieke [w]aarde onder twee sleutels:

`reg compare {{sleutelnaam1}} {{sleutelnaam2}} /v {{waarde}}`

- Vergelijk alle [s]ubsleutels en waarden van twee sleutels:

`reg compare {{sleutelnaam1}} {{sleutelnaam2}} /s`

- Toon [u]itsluitend de overeenkomsten ([s]ame) tussen de opgegeven sleutels:

`reg compare {{sleutelnaam1}} {{sleutelnaam2}} /os`

- Toon de verschillen en overeenkomsten ([a]ll) tussen de opgegeven sleutels:

`reg compare {{sleutelnaam1}} {{sleutelnaam2}} /oa`

- Vergelijk twee sleutels en toon niets ([n]othing):

`reg compare {{sleutelnaam1}} {{sleutelnaam2}} /on`
