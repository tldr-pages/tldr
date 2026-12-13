# mkfs.ntfs

> Cria um sistema de arquivos NTFS dentro de uma partição.
> Mais informações: <https://manned.org/mkfs.ntfs>.

- Cria um sistema de arquivos NTFS dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.ntfs {{/dev/sdb1}}`

- Cria um sistema de arquivos NTFS com um rótulo de volume:

`sudo mkfs.ntfs {{[-L|--label]}} {{rótulo_de_volume}} {{/dev/sdb1}}`

- Cria um sistema de arquivos NTFS com um UUID específico:

`sudo mkfs.ntfs {{[-U|--with-uuid]}} {{uuid_escolhido}} {{/dev/sdb1}}`
