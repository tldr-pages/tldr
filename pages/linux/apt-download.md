# apt download

> Download binary packages into the current directory without installing them.
> More information: <https://manned.org/apt.8>.

- Download a package:

`apt download {{package}}`

- Download multiple packages:

`apt download {{package1 package2 ...}}`

- Download a specific version of a package:

`apt download {{package}}={{version}}`

- Download a package from a specific release:

`apt download {{package}}/{{release}}`

- Print the URIs of the package files instead of downloading them:

`apt download --print-uris {{package}}`
