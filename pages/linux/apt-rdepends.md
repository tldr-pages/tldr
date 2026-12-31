# apt rdepends

> Show the reverse dependencies of a package, i.e. the packages that depend on it.
> See also: `apt depends`.
> More information: <https://manned.org/apt.8>.

- Show the packages that depend on a package:

`apt rdepends {{package}}`

- Show the reverse dependencies of multiple packages:

`apt rdepends {{package1 package2 ...}}`

- Show only the reverse dependencies that are currently installed:

`apt rdepends --installed {{package}}`

- Show the reverse dependencies recursively:

`apt rdepends --recurse {{package}}`
