# mvn

> Apache Maven: Java tabanlı projeleri derle ve yönet.
> Daha fazla bilgi için: <https://manned.org/mvn>.

- Bir projeyi derle:

`mvn compile`

- Derle ve derlenen kodu `jar` gibi dağıtılabilir biçiminde paketle:

`mvn package`

- Birim testlerini atlayarak derle ve paketle:

`mvn package {{[-D|--define]}} skipTests`

- Derlenen paketi yerel Maven deposuna kur (bu komut compile ve package komutlarını da çalıştırır):

`mvn install`

- Derleme çıktılarını target dizininden sil:

`mvn clean`

- Önce temizle, ardından package aşamasını çalıştır:

`mvn clean package`

- Önce temizle, ardından kodu belirli bir derleme profiliyle paketle:

`mvn clean {{[-P|--activate-profiles]}} {{profil}} package`

- Main metodu olan bir sınıfı çalıştır:

`mvn exec:java {{[-D|--define]}} exec.mainClass="{{com.example.Main}}" {{[-D|--define]}} exec.args="{{argüman1 argüman2 ...}}"`
