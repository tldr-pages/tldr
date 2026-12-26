# journalctl

> systemd பதிவேட்டை வினவு.
> மேலும் காண்க: `dmesg`.
> மேலும் விவரத்திற்கு: <https://www.freedesktop.org/software/systemd/man/latest/journalctl.html>.

- கடைசி `n` வரிகளைக் காட்டி, புதிய செய்திகளைத் தொடர்ந்து கண்காணி (பாரம்பரிய syslog-க்கான `tail --follow` போல):

`journalctl {{[-n|--lines]}} {{n}} {{[-f|--follow]}}`

- கடைசி பணிநிறுத்தத்திற்கு முந்தைய boot-இன் முன்னுரிமை நிலை 3 (பிழைகள்) கொண்ட அனைத்து செய்திகளையும் காட்டு:

`journalctl {{[-b|--boot]}} -1 {{[-p|--priority]}} 3`

- ஒரு குறிப்பிட்ட அலகின் அனைத்து செய்திகளையும் காட்டு:

`journalctl {{[-u|--unit]}} {{அலகு}}`

- ஒரு அலகு கடைசியாகத் தொடங்கியதிலிருந்து அதன் பதிவுகளைக் காட்டு:

`journalctl _SYSTEMD_INVOCATION_ID=$(systemctl show --value --property=InvocationID {{அலகு}})`

- ஒரு நேர வரம்பிற்குள் செய்திகளை வடிகட்டு (நேரமுத்திரை அல்லது "yesterday" போன்ற குறியீடுகள்):

`journalctl {{[-S|--since]}} {{now|today|yesterday|tomorrow|...}} {{[-U|--until]}} "{{YYYY-MM-DD HH:MM:SS}}"`

- ஒரு குறிப்பிட்ட செயல்முறையின் அனைத்து செய்திகளையும் காட்டு:

`journalctl _PID={{செயல்முறை_அடையாளம்}}`

- ஒரு குறிப்பிட்ட இயக்கக்கோப்பின் அனைத்து செய்திகளையும் காட்டு:

`journalctl {{இயக்கக்கோப்பிற்கான/பாதை}}`

- 2 நாட்களுக்கு மேல் பழைய பதிவுகளை நீக்கு:

`journalctl --vacuum-time 2d`
