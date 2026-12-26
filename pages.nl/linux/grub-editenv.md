# grub-editenv

> Bewerk omgevingsvariabelen van GRUB.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/grub.html>.

- Stel een standaard opstartitem in (ervan uitgaande dat het opstartitem al bestaat):

`grub-editenv /boot/grub/grubenv set default={{Ubuntu}}`

- Toon alle omgevingsvariabelen van GRUB:

`grub-editenv /boot/grub/grubenv list`

- Zet de variabele `saved_entry` terug naar de standaardwaarde:

`grub-editenv /boot/grub/grubenv unset saved_entry`
