# gst-launch-1.0 vulkanh264enc

> Codeer video naar h264 met de Vulkan-API.
> Meer informatie: <https://gstreamer.freedesktop.org/documentation/vulkan/vulkanh264enc.html>.

- Codeer h264-video:

`gst-launch-1.0 {{videotestsrc}} ! vulkanupload ! vulkanh264enc ! h264parse ! {{filesink location=pad/naar/bestand.h264}}`
