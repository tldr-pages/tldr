# vaultcmd

> Manage and interact with the Windows Credential Manager.
> See also: `cmdkey`.
> More information: <https://support.microsoft.com/windows/security/credential-manager-in-windows>.

- List all currently loaded vaults and their GUIDs:

`vaultcmd /list`

- List all credentials stored in a specific vault:

`vaultcmd /listcreds:"{{vault_name|vault_guid}}" /all`

- Add a new credential to a vault:

`vaultcmd /addcreds:"{{vault_name|vault_guid}}" /credtype:{{schema_name|schema_guid}} /identity:{{identity}} /authenticator:{{authenticator}} /resource:{{resource}} /savedBy:{{application_name}}`

- Delete a credential from a vault:

`vaultcmd /deletecreds:"{{vault_name|vault_guid}}" /credtype:{{schema_name|schema_guid}} /identity:{{identity}} /resource:{{resource}}`
