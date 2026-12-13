# mkfs.xfs

> Cria um sistema de arquivos XFS dentro de uma partição.
> Mais informações: <https://manned.org/mkfs.xfs>.

- Cria um sistema de arquivos XFS dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.xfs {{/dev/sdb1}}`

- Cria um sistema de arquivos XFS com um rótulo de volume:

`sudo mkfs.xfs -L {{rótulo_de_volume}} {{/dev/sdb1}}`
