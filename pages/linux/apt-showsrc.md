# apt showsrc

> Display source package records matching the given package names.
> More information: <https://manned.org/apt.8>.

- Display source package records for a specific package:

`apt showsrc {{package}}`

- Display source package records for multiple packages:

`apt showsrc {{package1 package2 ...}}`

- Display records only for exact source package names (ignoring binary package names):

`apt showsrc --only-source {{package}}`
