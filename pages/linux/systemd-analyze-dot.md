# systemd-analyze dot

> Dump the dependency graph between units in GraphViz `.dot` format..
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Write the full dependency graph to a file::

``systemd-analyze dot > {{path/to/graph.dot}}``

- Restrict the graph to edges matching glob patterns::

``systemd-analyze dot --from-pattern {{*.service}} --to-pattern {{*.target}} > {{path/to/graph.dot}}``
