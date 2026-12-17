# mkfs.cramfs

> Cria um sistema de arquivos ROM dentro de uma partição.
> Mais informações: <https://manned.org/mkfs.cramfs>.

- Cria um sistema de arquivos ROM, a partir de uma pasta, para dentro da partição 1 no dispositivo b (`sdb1`):

`sudo mkfs.cramfs {{caminho/para/pasta}} {{/dev/sdb1}}`

- Cria um sistema de arquivos ROM com um rótulo de volume:

`sudo mkfs.cramfs -n {{rotulo_de_volume}} {{caminho/para/pasta}} {{/dev/sdb1}}`
