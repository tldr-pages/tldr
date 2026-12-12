# grub-set-default

> Stel het standaard opstartitem voor GRUB in.
> Meer informatie: <https://manned.org/grub-set-default>.

- Stel het standaard opstartitem in op een itemnummer, naam of identifier:

`sudo grub-set-default {{itemnummer}}`

- Stel het standaard opstartitem in op een itemnummer, naam of identifier voor een alternatieve bootmap:

`sudo grub-set-default --boot-directory /{{pad/naar/boot_map}} {{itemnummer}}`
