# reg copy

> Kopieer sleutels en hun waarden in het register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-copy>.

- Kopieer een registersleutel naar een nieuwe registerlocatie:

`reg copy {{oude_sleutelnaam}} {{nieuwe_sleutelnaam}}`

- Kopieer een registersleutel recursief (met alle [s]ubsleutels) naar een nieuwe registerlocatie:

`reg copy {{oude_sleutelnaam}} {{nieuwe_sleutelnaam}} /s`

- Kopieer een registersleutel [f]orceer (zonder bevestiging):

`reg copy {{oude_sleutelnaam}} {{nieuwe_sleutelnaam}} /f`
