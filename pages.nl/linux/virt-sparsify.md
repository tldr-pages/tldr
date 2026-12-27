# virt-sparsify

> Maak schijfimages van virtuele machines thin-provisioned.
> Opmerking: Gebruik dit alleen voor offline machines om gegevenscorruptie te voorkomen.
> Meer informatie: <https://manned.org/virt-sparsify>.

- Maak een gesparsifieerde, gecomprimeerde image zonder snapshots van een niet-gesparsifieerde image:

`virt-sparsify --compress {{pad/naar/image.qcow2}} {{pad/naar/nieuwe_image.qcow2}}`

- Maak een image ter plekke sparse:

`virt-sparsify --in-place {{pad/naar/image.img}}`

- Converteer van het ene imageformaat naar het andere:

`virt-sparsify {{pad/naar/image}} --convert {{qcow2|raw|vdi|...}} {{pad/naar/nieuwe_image}}`
