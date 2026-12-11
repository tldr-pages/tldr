# poetry

> Python paketlerini ve bağımlılıklarını yönet.
> `about`, `check`, `env` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Ayrıca bakınız: `asdf`, `pipenv`, `hatch`.
> Daha fazla bilgi için: <https://python-poetry.org/docs/cli/>.

- Belirli bir adla yeni bir Poetry projesi oluştur:

`poetry new {{proje_adı}}`

- Bir bağımlılığı ve alt bağımlılıklarını kur ve geçerli dizindeki `pyproject.toml` dosyasına ekle:

`poetry add {{bağımlılık}}`

- Geçerli dizindeki `pyproject.toml` dosyasını kullanarak proje bağımlılıklarını kur:

`poetry install`

- Geçerli dizini etkileşimli olarak (etkileşimsiz için `-n` ekle) yeni bir Poetry projesi olarak başlat:

`poetry init`

- Tüm bağımlılıkların en son sürümünü al ve `poetry.lock` dosyasını güncelle:

`poetry update`

- Projenin sanal ortamında bir komut çalıştır:

`poetry run {{komut}}`

- Projenin `pyproject.toml` içindeki sürümünü yükselt:

`poetry version {{patch|minor|major|prepatch|preminor|premajor|prerelease}}`

- Projenin sanal ortamında bir kabuk aç (2.0'dan eski sürümlerde `poetry shell` kullan):

`eval "$(poetry env activate)"`
