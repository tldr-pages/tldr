# steamos-verity

> Enable, disable, or verify block-level verification on the running SteamOS root filesystem.
> Note: On newer SteamOS releases this command is an alias of `holo-verity`.
> More information: <https://gitlab.com/users/evlaV/projects>.

- Display the current verification status:

`sudo steamos-verity status`

- Enable block-level verification:

`sudo steamos-verity enable`

- Disable block-level verification:

`sudo steamos-verity disable`

- Verify the root filesystem against the stored root hash:

`sudo steamos-verity verify`
