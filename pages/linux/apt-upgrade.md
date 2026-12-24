# apt upgrade

> Install available upgrades of all installed packages without removing any package.
> See also: `apt full-upgrade`.
> More information: <https://manned.org/apt.8>.

- Upgrade all installed packages:

`sudo apt upgrade`

- Simulate the upgrade without making actual changes:

`apt upgrade {{[-s|--simulate]}}`

- Upgrade all installed packages and automatically answer yes to all prompts:

`sudo apt upgrade {{[-y|--yes]}}`

- Download the packages without unpacking or installing them:

`sudo apt upgrade {{[-d|--download-only]}}`
