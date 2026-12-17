# mkfs.f2fs

> Cria um sistema de arquivos F2FS dentro de uma partição.
> Mais informações: <https://manned.org/mkfs.f2fs>.

- Cria um sistema de arquivos F2FS dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.f2fs {{/dev/sdb1}}`

- Cria um sistema de arquivos F2FS com um rótulo de volume:

`sudo mkfs.f2fs -l {{rotulo_de_volume}} {{/dev/sdb1}}`
