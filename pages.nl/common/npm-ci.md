# npm ci

> Schone installatie van `npm`-projectafhankelijkheden voor geautomatiseerde omgevingen.
> Installeert pakketten op basis van `package-lock.json` of `npm-shrinkwrap.json`.
> Meer informatie: <https://docs.npmjs.com/cli/npm-ci/>.

- Installeer projectafhankelijkheden uit `package-lock.json` of `npm-shrinkwrap.json`:

`npm ci`

- Installeer projectafhankelijkheden maar sla het opgegeven type afhankelijkheid over:

`npm ci --omit {{dev|optional|peer}}`

- Installeer projectafhankelijkheden zonder pre-/post-scripts uit `package.json` uit te voeren:

`npm ci --ignore-scripts`
