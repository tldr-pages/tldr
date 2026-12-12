# apk

> Gerenciador de pacotes da distribuição Alpine.
> Mais informações: <https://wiki.alpinelinux.org/wiki/Alpine_Package_Keeper>.

- Atualiza os índices dos pacotes disponíveis e todos os pacotes:

`apk upgrade {{[-U|--update-cache]}}`

- Apenas atualiza os índices dos pacotes disponíveis:

`apk update`

- Instala um pacote:

`apk add {{pacote}}`

- Remove um pacote:

`apk del {{pacote}}`

- Repara ou atualiza um pacote sem modificar as principais dependências:

`apk fix {{pacote}}`

- Procura um pacote especificando alguma palavra-chave em seu nome e lista os resultados com suas descrições:

`apk search {{[-v|--verbose]}} {{palavra_chave}}`

- Procura um pacote especificando alguma palavra-chave em sua descrição:

`apk search {{[-d|--description]}} {{palavra_chave}}`

- Exibe informações sobre um pacote:

`apk info {{pacote}}`
