# bfg

> Verwijder grote bestanden of wachtwoorden uit de Git-geschiedenis, zoals `git filter-branch`.
> Opmerking: Als je repository met een remote is verbonden, moet je er geforceerd naar pushen.
> Meer informatie: <https://rtyley.github.io/bfg-repo-cleaner/>.

- Verwijder een bestand met gevoelige gegevens, maar laat de laatste commit ongemoeid:

`bfg --delete-files {{bestand_met_gevoelige_gegevens}}`

- Verwijder alle tekst die in het opgegeven bestand staat overal waar deze in de geschiedenis van de repository voorkomt:

`bfg --replace-text {{pad/naar/bestand.txt}}`
