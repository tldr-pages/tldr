# sed

> Edita texto de uma maneira programável.
> Veja também: `awk`, `ed`.
> Mais informações: <https://www.gnu.org/software/sed/manual/sed.html>.

- Substitui todas as ocorrências de `apple` (`regex` básica) por `mango` (`regex` básica) em todas as linhas de entrada e imprime o resultado na `stdout`:

`{{comando}} | sed 's/apple/mango/g'`

- Substitui todas as ocorrências de `apple` (`regex` básica) por `mango` (`regex` básica) em um arquivo específico e sobrescreve o arquivo original:

`sed {{[-i|--in-place]}} 's/apple/mango/g' {{caminho/para/arquivo}}`

- Executa várias substituições de uma só vez:

`{{comando}} | sed -e '{{s/apple/mango/g}}' -e '{{s/orange/lime/g}}'`

- Utiliza um delimitador personalizado (útil quando o padrão de busca contém barras):

`{{comando}} | sed '{{s#////#____#g}}'`

- Deleta as linhas 1 a 5 de um arquivo e guarda o arquivo original com a extensão `.orig`:

`sed {{[-i|--in-place=]}}.orig '1,5d' {{caminho/para/arquivo}}`

- Imprime apenas a primeira linha na `stdout`:

`{{comando}} | sed {{[-n|--quiet]}} '1p'`

- Adiciona uma nova linha no início de um arquivo, sobrescrevendo o arquivo original:

`sed {{[-i|--in-place]}} '1i\sua nova linha de texto\' {{caminho/para/arquivo}}`

- Deleta as linhas em branco (com ou sem espaços/tabs) de um arquivo, sobrescrevendo o arquivo original:

`sed {{[-i|--in-place]}} '/^[[:space:]]*$/d' {{caminho/para/arquivo}}`
