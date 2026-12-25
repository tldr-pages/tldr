# kbd_mode

> Show or change the keyboard mode of a Linux virtual console.
> Note: Changing to a mode other than ASCII or Unicode may make the keyboard unusable, so this command is mainly intended for recovering from an incorrect keyboard state (e.g. over SSH).
> More information: <https://manned.org/kbd_mode>.

- Show the current keyboard mode:

`kbd_mode`

- Set the keyboard to ASCII mode (XLATE):

`kbd_mode {{[-a|--ascii]}}`

- Set the keyboard to Unicode mode (UNICODE):

`kbd_mode {{[-u|--unicode]}}`

- Set the keyboard to keycode mode (MEDIUMRAW):

`kbd_mode {{[-k|--keycode]}}`

- Set the keyboard to scancode mode (RAW):

`kbd_mode {{[-s|--scancode]}}`

- Set the keyboard mode of a specific console:

`sudo kbd_mode {{[-C|--console]}} {{/dev/ttyN}} {{[-u|--unicode]}}`

- Force a keyboard mode change even if it makes the keyboard unusable:

`kbd_mode {{[-f|--force]}} {{[-u|--unicode]}}`
