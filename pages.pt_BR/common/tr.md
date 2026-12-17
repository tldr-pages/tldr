# tr

> Converte caracteres: faz substituições com base em caracteres individuais e conjuntos de caracteres.
> Mais informações: <https://www.gnu.org/software/coreutils/manual/html_node/tr-invocation.html>.

- Substitui todas as ocorrências de um caractere em um arquivo e imprime o resultado:

`tr <{{caminho/para/arquivo}} {{caractere_a_buscar}} {{caractere_substituto}}`

- Substitui todas as ocorrências de um caractere na saída de outro comando:

`echo {{texto}} | tr {{caractere_a_buscar}} {{caractere_substituto}}`

- Mapeia cada caractere do primeiro conjunto para o caractere correspondente do segundo conjunto:

`tr <{{caminho/para/arquivo}} '{{abcd}}' '{{jkmn}}'`

- Remove da entrada todas as ocorrências do conjunto de caracteres especificado:

`tr <{{caminho/para/arquivo}} {{[-d|--delete]}} '{{caracteres_de_entrada}}'`

- Comprime uma sequência de caracteres idênticos em um único caractere:

`tr <{{caminho/para/arquivo}} {{[-s|--squeeze-repeats]}} '{{caracteres_de_entrada}}'`

- Converte o conteúdo de um arquivo para letras maiúsculas:

`tr <{{caminho/para/arquivo}} "[:lower:]" "[:upper:]"`

- Remove os caracteres não imprimíveis de um arquivo:

`tr <{{caminho/para/arquivo}} {{[-cd|--complement --delete]}} "[:print:]"`
