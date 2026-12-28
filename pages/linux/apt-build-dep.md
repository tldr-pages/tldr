# apt build-dep

> Install or remove packages to satisfy the build dependencies of a source package.
> Note: Requires `deb-src` entries in the configured package sources.
> More information: <https://manned.org/apt.8>.

- Install the build dependencies of a package:

`sudo apt build-dep {{package}}`

- Install the build dependencies of multiple packages:

`sudo apt build-dep {{package1 package2 ...}}`

- Treat the arguments as source package names only:

`sudo apt build-dep --only-source {{source_package}}`

- Install the build dependencies for a specific host architecture (e.g. for cross-compiling):

`sudo apt build-dep {{[-a|--host-architecture]}} {{architecture}} {{package}}`

- Install the build dependencies for specific build profiles:

`sudo apt build-dep {{[-P|--build-profiles]}} {{profile1,profile2,...}} {{package}}`

- Install only the architecture-dependent build dependencies:

`sudo apt build-dep --arch-only {{package}}`

- Install only the architecture-independent build dependencies:

`sudo apt build-dep --indep-only {{package}}`

- Simulate installing the build dependencies without changing the system:

`apt build-dep {{[-s|--simulate]}} {{package}}`
