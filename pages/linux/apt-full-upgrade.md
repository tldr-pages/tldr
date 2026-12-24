# apt full-upgrade

> Upgrade all installed packages, removing currently installed packages if needed to upgrade the system as a whole.
> See also: `apt upgrade`.
> More information: <https://manned.org/apt.8>.

- Upgrade all installed packages, removing packages if needed:

`sudo apt full-upgrade`

- Simulate the upgrade without making actual changes:

`apt full-upgrade {{[-s|--simulate]}}`

- Upgrade all installed packages and automatically answer yes to all prompts:

`sudo apt full-upgrade {{[-y|--yes]}}`

- Download the packages without unpacking or installing them:

`sudo apt full-upgrade {{[-d|--download-only]}}`
