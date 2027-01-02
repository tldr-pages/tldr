# apt satisfy

> Satisfy dependency strings, as used in the `Build-Depends` field of source packages.
> More information: <https://manned.org/apt.8>.

- Install the packages needed to satisfy a dependency string:

`sudo apt satisfy "{{package1}}, {{package2}}"`

- Satisfy a dependency with a minimum version:

`sudo apt satisfy "{{package}} (>= {{version}})"`

- Satisfy a dependency string with alternatives:

`sudo apt satisfy "{{package1 | package2}}"`

- Satisfy multiple dependency strings:

`sudo apt satisfy "{{package1}}" "{{package2}} (>= {{version}})"`

- Remove packages that conflict with a dependency string, by prefixing it with `Conflicts: `:

`sudo apt satisfy "Conflicts: {{package1, package2}}"`

- Satisfy a dependency and conflict at the same time:

`sudo apt satisfy "{{package1}}" "Conflicts: {{package2}}"`

- Satisfy a dependency string restricted to a specific architecture:

`sudo apt satisfy "{{package}} [{{amd64}}]"`

- Simulate satisfying a dependency string without changing the system:

`apt satisfy {{[-s|--simulate]}} "{{package}}"`
