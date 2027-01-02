# ykpersonalize

> Personalize and configure YubiKey OTP slots and settings.
> More information: <https://developers.yubico.com/yubikey-personalization/Manuals/ykpersonalize.1.html>.

- Program slot 1 with a specific 32-character hex AES key and modhex public identity:

`ykpersonalize -1 -ofixed={{cccccccccccc}} -a{{0123456789abcdef0123456789abcdef}}`

- Program slot 2 in static password mode with a random AES key:

`ykpersonalize -2 -a`

- Program slot 1 in HMAC-SHA1 challenge-response mode:

`ykpersonalize -1 -ochal-resp -ochal-hmac -a{{0123456789abcdef0123456789abcdef01234567}}`

- Swap the configurations of slot 1 and slot 2:

`ykpersonalize -x`

- Delete the configuration in slot 1:

`ykpersonalize -1 -z`

- Save the configuration to a file instead of writing it to a YubiKey:

`ykpersonalize -1 -a -s{{path/to/file.ycfg}}`
