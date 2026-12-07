# apt why

> Show the reason why a package is installed.
> Note: Requires APT 3.1 or newer. Accepts only a single package.
> See also: `apt why-not`.
> More information: <https://manned.org/apt.8>.

- Show the dependency chain that causes a package to be installed:

`apt why {{package}}`

- Show the reason without colored output:

`apt why --no-color {{package}}`
