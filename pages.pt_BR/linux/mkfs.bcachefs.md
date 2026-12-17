# mkfs.bcachefs

> Cria um sistema de arquivos bcachefs dentro de uma partição.
> Veja também: `bcachefs`.
> Mais informações: <https://bcachefs-docs.readthedocs.io/en/latest/mgmt-formatting.html>.

- Cria um sistema de arquivos bcachefs dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.bcachefs {{/dev/sdb1}}`

- Cria um sistema de arquivos bcachefs com um rótulo de volume:

`sudo mkfs.bcachefs {{[-L|--fs_label]}} {{rotulo_de_volume}} {{/dev/sdb1}}`
