# modprobe

> Aggiungi o rimuovi moduli dal kernel Linux.
> Vedi anche: `lsmod`, `kmod`.
> Maggiori informazioni: <https://manned.org/modprobe>.

- Simula il caricamento di un modulo nel kernel:

`modprobe {{[-n|--dry-run]}} {{nome_modulo}}`

- Carica un modulo nel kernel:

`sudo modprobe {{nome_modulo}}`

- Carica più moduli:

`sudo modprobe {{[-a|--all]}} {{nome_modulo1 nome_modulo2 ...}}`

- Rimuovi un modulo dal kernel:

`sudo modprobe {{[-r|--remove]}} {{nome_modulo}}`

- Rimuovi dal kernel un modulo e quelli che dipendono da esso:

`sudo modprobe {{[-r|--remove]}} --remove-holders {{nome_modulo}}`

- Mostra le dipendenze di un modulo del kernel:

`sudo modprobe {{[-D|--show-depends]}} {{nome_modulo}}`
