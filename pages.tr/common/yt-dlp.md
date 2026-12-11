# yt-dlp

> Ek özellikler ve düzeltmeler içeren bir youtube-dl çatalı.
> YouTube'dan ve diğer web sitelerinden video indir.
> Ayrıca bakınız: `ytfzf`.
> Daha fazla bilgi için: <https://github.com/yt-dlp/yt-dlp#usage-and-options>.

- Bir videoyu ya da oynatma listesini indir (varsayılan seçenekler aşağıdaki komutta):

`yt-dlp "{{https://www.youtube.com/watch?v=oHg5SJYRHA0}}"`

- Bir video için indirilebilecek biçimleri listele:

`yt-dlp {{[-F|--list-formats]}} "{{https://www.youtube.com/watch?v=oHg5SJYRHA0}}"`

- Bir videoyu ya da oynatma listesini mevcut en iyi MP4 videoyla indir (varsayılan "bv\*+ba/b"):

`yt-dlp {{[-f|--format]}} "{{bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]}}" "{{https://www.youtube.com/watch?v=oHg5SJYRHA0}}"`

- Bir videodan sesi çıkar (ffmpeg veya ffprobe gerektirir):

`yt-dlp {{[-x|--extract-audio]}} "{{https://www.youtube.com/watch?v=oHg5SJYRHA0}}"`

- Çıkarılan sesin biçimini ve kalitesini belirt (0 (en iyi) ile 10 (en kötü) arası, varsayılan 5):

`yt-dlp {{[-x|--extract-audio]}} --audio-format {{mp3}} --audio-quality {{0}} "{{https://www.youtube.com/watch?v=oHg5SJYRHA0}}"`

- Bir oynatma listesinden yalnızca ikinci, dördüncü, beşinci, altıncı ve son öğeleri indir (ilk öğe 0 değil 1'dir):

`yt-dlp {{[-I|--playlist-items]}} 2,4:6,-1 "{{https://youtube.com/playlist?list=PLbzoR-pLrL6pTJfLQ3UwtB-3V4fimdqnA}}"`

- Bir YouTube kanalının/kullanıcısının tüm oynatma listelerini, her listeyi ayrı bir dizinde tutarak indir:

`yt-dlp {{[-o|--output]}} "{{%(uploader)s/%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s}}" "{{https://www.youtube.com/user/TheLinuxFoundation/playlists}}"`

- Bir Udemy kursunu, her bölümü ayrı bir dizinde tutarak indir:

`yt-dlp {{[-u|--username]}} {{kullanıcı}} {{[-p|--password]}} {{parola}} {{[-P|--paths]}} "{{yol/dizin}}" {{[-o|--output]}} "{{%(playlist)s/%(chapter_number)s - %(chapter)s/%(title)s.%(ext)s}}" "{{https://www.udemy.com/java-tutorial}}"`
