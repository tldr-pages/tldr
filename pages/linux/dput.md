# dput

> Upload Debian packages to a remote package repository.
> See also: `debuild`, `dpkg-buildpackage`.
> More information: <https://manpages.debian.org/latest/dput/dput.1.html>.

- Upload a package to the default host:

`dput {{path/to/package}}.changes`

- Upload a package to a specific host (e.g. `ubuntu`, `mentors`, or `ftp-master`):

`dput {{host}} {{path/to/package}}.changes`

- Upload a source package to an Ubuntu Launchpad PPA:

`dput ppa:{{username}}/{{ppa_name}} {{path/to/package}}.changes`

- Simulate an upload without transferring any files:

`dput {{[-s|--simulate]}} {{host}} {{path/to/package}}.changes`

- Force an upload even if a `.upload` log file already exists:

`dput {{[-f|--force]}} {{host}} {{path/to/package}}.changes`

- Upload a package to a delayed queue (0 to 15 days):

`dput {{[-e|--delayed]}} {{0..15}} {{host}} {{path/to/package}}.changes`

- Run `lintian` before uploading a package:

`dput {{[-l|--lintian]}} {{host}} {{path/to/package}}.changes`

- List all configured hosts:

`dput {{[-H|--host-list]}}`
