# systemd-analyze condition

> Test the truth value of `Condition...=` and `Assert...=` settings from unit files without starting the units.
> See also: `systemd-analyze`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- Evaluate a condition expression:

`systemd-analyze condition {{ConditionPathExists={{/etc/passwd}}}}`

- Evaluate an assert expression:

`systemd-analyze condition {{AssertFileIsExecutable={{/usr/bin/foo}}}}`
