# npm sbom

> Genereer een Software Bill of Materials (SBOM) voor je Node.js-project.
> Meer informatie: <https://docs.npmjs.com/cli/npm-sbom/>.

- Toon een lijst met alle afhankelijkheden in je project:

`npm sbom`

- Sluit zowel `dev`- als `optional`-afhankelijkheden uit:

`npm sbom --omit dev --omit optional`

- Genereer een SBOM uitsluitend op basis van `package-lock.json`:

`npm sbom --package-lock-only`
