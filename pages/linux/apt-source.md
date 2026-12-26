# apt source

> Download and unpack the source code of packages.
> Note: Requires `deb-src` entries in the configured package sources.
> More information: <https://manned.org/apt.8>.

- Download and unpack the source code of a package into the current directory:

`apt source {{package}}`

- Download and unpack the source code of multiple packages:

`apt source {{package1 package2 ...}}`

- Download and unpack a specific version of a package's source code:

`apt source {{package}}={{version}}`

- Download and unpack a package's source code from a specific release:

`apt source {{package}}/{{release}}`

- Download the source archives without unpacking them:

`apt source {{[-d|--download-only]}} {{package}}`

- Print the URIs of the source files instead of downloading them:

`apt source --print-uris {{package}}`
