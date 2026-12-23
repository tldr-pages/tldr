# reg delete

> Verwijder sleutels of hun waarden uit het register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-delete>.

- Verwijder een specifieke registersleutel:

`reg delete {{sleutelnaam}}`

- Verwijder een [w]aarde onder een specifieke sleutel:

`reg delete {{sleutelnaam}} /v {{waarde}}`

- Verwijder [a]lle [w]aarden recursief onder de opgegeven sleutel:

`reg delete {{sleutelnaam}} /va`

- Verwijder [a]lle [w]aarden recursief onder een sleutel [f]orceer (zonder bevestiging):

`reg delete {{sleutelnaam}} /f /va`
