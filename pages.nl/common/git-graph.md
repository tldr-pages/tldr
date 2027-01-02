# git graph

> Visualiseer Git-geschiedenisgrafieken volgens een branchingmodel.
> Meer informatie: <https://github.com/git-bahn/git-graph>.

- Toon de commitgrafiek van de huidige repository:

`git graph`

- Toon alleen het opgegeven aantal meest recente commits:

`git graph {{[-n|--max-count]}} {{aantal}}`

- Gebruik een andere lijnstijl:

`git graph {{[-s|--style]}} {{normal|round|bold|double|ascii}}`

- Toon alleen lokale branches en verberg externe:

`git graph {{[-l|--local]}}`

- Toon de grafiek met een aangepast commitformaat:

`git graph {{[-f|--format]}} "{{%h%d %s (%an, %as)}}"`

- Toon de grafiek met een specifiek branchingmodel, alleen voor deze uitvoering:

`git graph {{[-m|--model]}} {{simple|git-flow|none}}`

- Stel het branchingmodel voor de huidige repository permanent in:

`git graph model {{simple|git-flow|none}}`
