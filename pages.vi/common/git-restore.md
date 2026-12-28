# git restore

> Khôi phục các tệp trong cây làm việc. Yêu cầu Git 2.23 trở lên.
> Xem thêm: `git checkout`, `git reset`.
> Thông tin thêm: <https://git-scm.com/docs/git-restore>.

- Khôi phục một tệp về phiên bản trong vùng tạm (staging area):

`git restore {{đường_dẫn/đến/tệp}}`

- Khôi phục một tệp về phiên bản trong một commit cụ thể:

`git restore {{[-s|--source]}} {{commit}} {{đường_dẫn/đến/tệp}}`

- Hủy mọi thay đổi chưa đưa vào vùng tạm trên các tệp Git đang theo dõi:

`git restore :/`

- Bỏ các thay đổi của một tệp khỏi vùng tạm mà vẫn giữ các thay đổi trong cây làm việc:

`git restore {{[-S|--staged]}} {{đường_dẫn/đến/tệp}}`

- Bỏ mọi thay đổi khỏi vùng tạm mà vẫn giữ các thay đổi trong cây làm việc:

`git restore {{[-S|--staged]}} :/`

- Khôi phục tất cả các tệp Git đang theo dõi về phiên bản tại `HEAD`, hủy mọi thay đổi trong cả vùng tạm và cây làm việc:

`git restore {{[-W|--worktree]}} {{[-S|--staged]}} :/`

- Chọn từng phần thay đổi cần hủy ở chế độ tương tác:

`git restore {{[-p|--patch]}}`
