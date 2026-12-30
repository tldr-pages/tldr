# hyprshutdown

> Gracefully close all applications and then exit Hyprland.
> Prevents applications from crashing or dying unexpectedly on logout.
> More information: <https://wiki.hypr.land/hypr-ecosystem/user/hyprshutdown/>.

- Gracefully close all applications and exit Hyprland:

`hyprshutdown`

- Show the shutdown dialog without closing applications or exiting Hyprland:

`hyprshutdown --dry-run`

- Use a custom label and run a command after Hyprland exits (e.g. power off the system):

`hyprshutdown {{[-t|--top-label]}} "{{Shutting down...}}" {{[-p|--post-cmd]}} "{{shutdown -P 0}}"`

- Switch to virtual terminal 2 after exiting (fixes the NVIDIA + SDDM black screen issue):

`hyprshutdown --vt {{2}}`
