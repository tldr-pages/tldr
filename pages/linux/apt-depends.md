# apt-depends

> Show a listing of each dependency a package has and all the possible other packages that can fulfill that dependency.
> More information: <https://manned.org/apt-cache.8>.

- Display all dependencies for a specific package:

`apt depends {{package}}`

- Display only important dependencies (`Depends` and `PreDepends`):

`apt depends {{[-i|--important]}} {{package}}`

- Display only installed dependencies:

`apt depends --installed {{package}}`

- Recursively display dependencies of dependencies:

`apt depends --recurse {{package}}`
