# git switch

> Chuyển giữa các nhánh Git. Yêu cầu Git 2.23 trở lên.
> Xem thêm: `git checkout`.
> Thông tin thêm: <https://git-scm.com/docs/git-switch>.

- Chuyển sang một nhánh có sẵn:

`git switch {{tên_nhánh}}`

- Tạo nhánh mới và chuyển sang nhánh đó:

`git switch {{[-c|--create]}} {{tên_nhánh}}`

- Tạo nhánh mới từ một commit có sẵn và chuyển sang nhánh đó:

`git switch {{[-c|--create]}} {{tên_nhánh}} {{commit}}`

- Quay lại nhánh trước:

`git switch -`

- Chuyển nhánh và cập nhật các mô-đun con đang hoạt động cho khớp với nhánh đích:

`git switch --recurse-submodules {{tên_nhánh}}`

- Chuyển nhánh và hợp nhất các thay đổi chưa commit trong cây làm việc với nội dung của nhánh đích:

`git switch {{[-m|--merge]}} {{tên_nhánh}}`

- Chuyển đến một thẻ hoặc commit ở chế độ tách rời (`detached HEAD`):

`git switch {{[-d|--detach]}} {{thẻ|commit}}`

- Tạo nhánh cục bộ theo dõi một nhánh trên kho từ xa và chuyển sang nhánh vừa tạo:

`git switch {{[-t|--track]}} {{tên_kho_từ_xa}}/{{nhánh}}`
