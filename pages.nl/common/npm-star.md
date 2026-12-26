# npm star

> Markeer een pakket als favoriet.
> Meer informatie: <https://docs.npmjs.com/cli/v11/npm-star>.

- Geef een ster aan een openbaar pakket uit de standaardregistry:

`npm star {{pakketnaam}}`

- Geef een ster aan een pakket binnen een specifieke scope:

`npm star @{{scope}}/{{pakketnaam}}`

- Geef een ster aan een pakket uit een specifieke registry:

`npm star {{pakketnaam}} --registry {{registry_url}}`

- Geef een ster aan een privépakket dat authenticatie vereist:

`npm star {{pakketnaam}} --auth-type {{legacy|oauth|web|saml}}`

- Geef een ster aan een pakket met een OTP voor tweestapsverificatie:

`npm star {{pakketnaam}} --otp {{otp}}`

- Geef een ster aan een pakket met gedetailleerde logging:

`npm star {{pakketnaam}} --loglevel verbose`

- Toon al je pakketten met een ster:

`npm star --list`

- Toon je pakketten met een ster uit een specifieke registry:

`npm star --list --registry {{registry_url}}`
