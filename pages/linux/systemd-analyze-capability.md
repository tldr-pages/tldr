# systemd-analyze capability

> List Linux capabilities and their numeric IDs.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>.

- List all capabilities known to systemd and the kernel:

`systemd-analyze capability`

- Look up a capability by name:

`systemd-analyze capability {{cap_net_bind_service}}`

- Look up a capability by numeric ID:

`systemd-analyze capability {{10}}`

- Decode a hexadecimal capability mask, such as `CapEff` from `/proc/PID/status`:

`systemd-analyze capability --mask {{hex_mask}}`
