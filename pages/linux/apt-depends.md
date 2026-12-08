# apt depends

> Show the dependencies of a package.
> See also: `apt rdepends`.
> More information: <https://manned.org/apt.8>.

- Show the dependencies of a package:

`apt depends {{package}}`

- Show the dependencies of multiple packages:

`apt depends {{package1 package2 ...}}`

- Show only the dependencies that are currently installed:

`apt depends --installed {{package}}`

- Show the dependencies recursively:

`apt depends --recurse {{package}}`
