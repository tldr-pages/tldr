# npm unstar

> Verwijder de favoriet-/sterrenmarkering van een pakket.
> Meer informatie: <https://docs.npmjs.com/cli/v11/npm-unstar>.

- Verwijder de ster van een openbaar pakket uit de standaardregistry:

`npm unstar {{pakketnaam}}`

- Verwijder de ster van een pakket binnen een specifieke scope:

`npm unstar @{{scope}}/{{pakketnaam}}`

- Verwijder de ster van een pakket uit een specifieke registry:

`npm unstar {{pakketnaam}} --registry {{registry_url}}`

- Verwijder de ster van een privépakket dat authenticatie vereist:

`npm unstar {{pakketnaam}} --auth-type {{legacy|oauth|web|saml}}`

- Verwijder de ster van een pakket met een OTP voor tweestapsverificatie:

`npm unstar {{pakketnaam}} --otp {{otp}}`

- Verwijder de ster van een pakket met een specifiek logniveau:

`npm unstar {{pakketnaam}} --loglevel {{silent|error|warn|notice|http|timing|info|verbose|silly}}`
