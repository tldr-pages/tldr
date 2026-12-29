# apt search

> Zoek naar pakketten op naam of beschrijving in de lijst met beschikbare pakketten.
> Meer informatie: <https://manned.org/apt.8>.

- Zoek naar pakketten waarvan de naam of beschrijving overeenkomt met een `regex`:

`apt search {{regex}}`

- Zoek naar pakketten die overeenkomen met alle opgegeven `regex`-patronen:

`apt search {{regex1 regex2 ...}}`

- Zoek alleen op naam naar pakketten en negeer hun lange beschrijvingen:

`apt search {{[-n|--names-only]}} {{regex}}`
