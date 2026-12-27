# apt showsrc

> Toon bronpakketrecords die overeenkomen met de opgegeven pakketnamen.
> Meer informatie: <https://manned.org/apt.8>.

- Toon bronpakketrecords voor een specifiek pakket:

`apt showsrc {{pakket}}`

- Toon bronpakketrecords voor meerdere pakketten:

`apt showsrc {{pakket1 pakket2 ...}}`

- Toon alleen records voor exacte bronpakketnamen (negeer namen van binaire pakketten):

`apt showsrc --only-source {{pakket}}`
