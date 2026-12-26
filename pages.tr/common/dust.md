# dust

> Hangi dizinlerin ne kadar disk alanı kullandığını hızla gösterir.
> Ayrıca bakınız: `du`, `ncdu`.
> Daha fazla bilgi için: <https://github.com/bootandy/dust#usage>.

- Geçerli dizinin disk kullanımını göster:

`dust`

- Bir veya daha fazla dizinin disk kullanımını göster:

`dust {{path/to/directory1 path/to/directory2 ...}}`

- 30 dizin göster (varsayılan olarak 21):

`dust {{[-n|--number-of-lines]}} 30`

- Geçerli dizinin disk kullanımını üç düzey derinliğe kadar göster:

`dust {{[-d|--depth]}} 3`

- Dizinleri en büyük dizin üstte olacak şekilde sırala:

`dust {{[-r|--reverse]}}`

- Bir dosyayı veya dizini yok say:

`dust {{[-X|--ignore-directory]}} {{path/to/file_or_directory}}`

- Yüzde çubuklarını ve yüzdeleri gizle:

`dust {{[-b|--no-percent-bars]}}`
