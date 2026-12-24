# systemd-cryptenroll

> Schrijf interactief methoden in of verwijder ze waarmee LUKS2-versleutelde apparaten worden ontgrendeld. Gebruikt een wachtwoord om het apparaat te ontgrendelen, tenzij anders opgegeven.
> Om een partitie tijdens het opstarten van het systeem te kunnen ontgrendelen, werk je het bestand `/etc/crypttab` of de initramfs bij.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html>.

- Schrijf een nieuw wachtwoord in (vergelijkbaar met `cryptsetup luksAddKey`):

`systemd-cryptenroll --password {{pad/naar/luks2_blokapparaat}}`

- Schrijf een nieuwe herstelsleutel in (d.w.z. een willekeurig gegenereerde wachtzin die als terugvaloptie kan dienen):

`systemd-cryptenroll --recovery-key {{pad/naar/luks2_blokapparaat}}`

- Toon beschikbare tokens, of schrijf een nieuw PKCS#11-token in:

`systemd-cryptenroll --pkcs11-token-uri {{list|auto|pkcs11_token_uri}} {{pad/naar/luks2_blokapparaat}}`

- Toon beschikbare FIDO2-apparaten, of schrijf een nieuw FIDO2-apparaat in (`auto` kan als apparaatnaam worden gebruikt als er maar één token is aangesloten):

`systemd-cryptenroll --fido2-device {{list|auto|path/to/fido2_hidraw_device}} {{pad/naar/luks2_blokapparaat}}`

- Schrijf een nieuw FIDO2-apparaat in met gebruikersverificatie (biometrie):

`systemd-cryptenroll --fido2-device {{auto|path/to/fido2_hidraw_device}} --fido2-with-user-verification yes {{pad/naar/luks2_blokapparaat}}`

- Ontgrendel met een FIDO2-apparaat en schrijf een nieuw FIDO2-apparaat in:

`systemd-cryptenroll --unlock-fido2-device {{pad/naar/fido2_hidraw_ontgrendelapparaat}} --fido2-device {{pad/naar/fido2_hidraw_inschrijfapparaat}} {{pad/naar/luks2_blokapparaat}}`

- Schrijf een TPM2-beveiligingschip in (alleen secure-boot-policy PCR) en vereis een extra alfanumerieke pincode:

`systemd-cryptenroll --tpm2-device {{auto|path/to/tpm2_block_device}} --tpm2-with-pin yes {{pad/naar/luks2_blokapparaat}}`

- Verwijder alle lege wachtwoorden/alle wachtwoorden/alle FIDO2-apparaten/alle PKCS#11-tokens/alle TPM2-beveiligingschips/alle herstelsleutels/alle methoden:

`systemd-cryptenroll --wipe-slot {{empty|password|fido2|pkcs#11|tpm2|recovery|all}} {{pad/naar/luks2_blokapparaat}}`
