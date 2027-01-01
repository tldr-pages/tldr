# git write-tree

> Laag-niveauhulpprogramma om een tree-object aan te maken op basis van de huidige index.
> Meer informatie: <https://git-scm.com/docs/git-write-tree>.

- Maak een tree-object aan op basis van de huidige index:

`git write-tree`

- Maak een tree-object aan zonder te controleren of de objecten waarnaar de map verwijst in de objectdatabase bestaan:

`git write-tree --missing-ok`

- Maak een tree-object aan dat een submap voorstelt (gebruikt om het tree-object voor een subproject in de genoemde submap te schrijven):

`git write-tree --prefix {{submap}}/`
