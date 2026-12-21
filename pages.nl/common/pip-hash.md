# pip hash

> Bereken hashes van pakketarchieven voor verificatie.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_hash/>.

- Genereer een hash voor een pakketbestand:

`pip hash {{pad/naar/pakket.whl}}`

- Genereer een hash met een specifiek algoritme:

`pip hash {{[-a|--algorithm]}} {{sha256|sha384|sha512|...}} {{pad/naar/pakket.whl}}`

- Genereer hashes voor meerdere bestanden:

`pip hash {{pad/naar/pakket1.whl pad/naar/pakket2.whl ...}}`

- Genereer een hash voor een gedownload archief:

`pip hash {{pad/naar/pakket.tar.gz}}`
