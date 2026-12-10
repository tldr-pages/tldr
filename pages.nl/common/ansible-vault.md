# ansible-vault

> Versleutel en ontsleutel waarden, datastructuren en bestanden binnen Ansible-projecten.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/vault_guide/index.html>.

- Maak een nieuw versleuteld vault-bestand aan met een prompt voor een wachtwoord:

`ansible-vault create {{pad/naar/vault_bestand}}`

- Bewerk, bekijk of vervang de sleutel van (versleutel opnieuw) een bestaand versleuteld vault-bestand met een prompt voor het wachtwoord:

`ansible-vault {{edit|view|rekey}} {{pad/naar/vault_bestand}}`

- Maak een nieuw versleuteld vault-bestand aan en gebruik een wachtwoordbestand om het te versleutelen:

`ansible-vault create --vault-password-file {{pad/naar/wachtwoord_bestand}} {{pad/naar/vault_bestand}}`

- Versleutel een bestaand platte-tekstbestand ter plekke met een wachtwoordbestand:

`ansible-vault encrypt --vault-password-file {{pad/naar/wachtwoord_bestand}} {{pad/naar/bestand}}`

- Versleutel een tekenreeks in het versleutelde-tekenreeksformaat van Ansible, met interactieve prompts:

`ansible-vault encrypt_string`

- Bekijk een versleuteld vault-bestand en gebruik een wachtwoordbestand om het te ontsleutelen:

`ansible-vault view --vault-password-file {{pad/naar/wachtwoord_bestand}} {{pad/naar/vault_bestand}}`

- Vervang de sleutel van (versleutel opnieuw) een reeds versleuteld vault-bestand met een nieuw wachtwoordbestand:

`ansible-vault rekey --vault-password-file {{pad/naar/oud_wachtwoord_bestand}} --new-vault-password-file {{pad/naar/nieuw_wachtwoord_bestand}} {{pad/naar/vault_bestand}}`
