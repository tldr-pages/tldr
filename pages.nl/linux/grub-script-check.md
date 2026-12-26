# grub-script-check

> Het programma `grub-script-check` neemt een GRUB-scriptbestand en controleert het op syntaxfouten.
> Het kan een pad als argument zonder optie krijgen. Als er geen wordt opgegeven, leest het van `stdin`.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/grub.html#Invoking-grub_002dscript_002dcheck>.

- Controleer een specifiek scriptbestand op syntaxfouten:

`grub-script-check {{pad/naar/grub_configuratiebestand}}`

- Toon elke invoerregel nadat deze is gelezen:

`grub-script-check {{[-v|--verbose]}}`

- Toon de help:

`grub-script-check --help`

- Toon de versie:

`grub-script-check --version`
