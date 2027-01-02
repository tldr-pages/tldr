# ffprobe

> Çoklu ortam akışlarını analiz eder.
> Daha fazla bilgi için: <https://ffmpeg.org/ffprobe.html>.

- Bir medya dosyasındaki akışlarla ilgili tüm bilgileri göster:

`ffprobe {{[-v|-loglevel]}} error -show_streams {{input.mp4}}`

- Medya dosyasının süresini göster:

`ffprobe {{[-v|-loglevel]}} error -show_entries format=duration {{[-of|-output_format]}} default=noprint_wrappers=1:nokey=1 {{input.mp4}}`

- Videonun kare hızını göster:

`ffprobe {{[-v|-loglevel]}} error -select_streams v:0 -show_entries stream=avg_frame_rate {{[-of|-output_format]}} default=noprint_wrappers=1:nokey=1 {{input.mp4}}`

- Videonun genişliğini veya yüksekliğini göster:

`ffprobe {{[-v|-loglevel]}} error -select_streams v:0 -show_entries stream={{width|height}} {{[-of|-output_format]}} default=noprint_wrappers=1:nokey=1 {{input.mp4}}`

- Videonun ortalama bit hızını göster:

`ffprobe {{[-v|-loglevel]}} error -select_streams v:0 -show_entries stream=bit_rate {{[-of|-output_format]}} default=noprint_wrappers=1:nokey=1 {{input.mp4}}`
