# git graph

> Visualize Git history graphs following a branching model.
> More information: <https://github.com/git-bahn/git-graph>.

- Show the commit graph of the current repository:

`git graph`

- Show only the given number of most recent commits:

`git graph {{[-n|--max-count]}} {{count}}`

- Use a different line style:

`git graph {{[-s|--style]}} {{normal|round|bold|double|ascii}}`

- Show only local branches, hiding remote ones:

`git graph {{[-l|--local]}}`

- Show the graph with a custom commit format:

`git graph {{[-f|--format]}} "{{%h%d %s (%an, %as)}}"`

- Show the graph using a specific branching model for this run only:

`git graph {{[-m|--model]}} {{simple|git-flow|none}}`

- Permanently set the branching model for the current repository:

`git graph {{[-m|--model]}} {{simple|git-flow|none}}`
