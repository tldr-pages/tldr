# git-lfs-transfer

> Server-side-implementatie van het pure SSH-overdrachtsprotocol van Git LFS.
> Hiermee kan Git LFS grote bestanden via SSH in plaats van HTTPS uploaden en downloaden.
> Meer informatie: <https://github.com/charmbracelet/git-lfs-transfer#usage>.

- Upload grote bestanden die door Git LFS worden gevolgd naar een repository:

`git-lfs-transfer {{pad/naar/repo.git}} upload`

- Download grote bestanden die door Git LFS worden gevolgd uit een repository:

`git-lfs-transfer {{pad/naar/repo.git}} download`
