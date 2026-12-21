# Hướng dẫn merge `develop` vào `main` -- Flask Blog

Tài liệu này tổng hợp cách xử lý tình trạng Git hiện tại của project
`Flask_Blog`, đồng thời giữ database SQLite trên máy và ngừng theo dõi
các file không nên đưa lên GitHub.

## 1. Tình trạng hiện tại

Theo kết quả terminal đã cung cấp:

-   Đang ở nhánh `main`.
-   `main` đã có 5 commit chưa push lên `origin/main`.
-   Database `instance/site.db` có 2 bảng: `user`, `post`.
-   Database có 2 Users và 7 Posts.
-   `.gitignore` đã có các quy tắc bỏ qua `instance/`, `*.db`,
    `__pycache__/`, `*.py[cod]`, `.venv/`.
-   Lệnh `git stash pop` gây conflict `modify/delete` với
    `instance/site.db`.
-   Git báo phiên bản database từ stash vẫn còn trong working tree và
    stash entry được giữ lại.

**Không chạy `git stash pop` lần nữa và không xóa các stash lúc này.**

## 2. Sao lưu database

Mở CMD tại thư mục repository:

``` cmd
cd /d D:\python_learning\Flask_Blog
```

Nếu chưa tạo bản sao lưu, chạy:

``` cmd
copy instance\site.db instance\site_backup.db
```

Kiểm tra cả hai file:

``` cmd
dir instance\site.db
dir instance\site_backup.db
```

Không xóa hoặc ghi đè `site.db` nếu chưa xác nhận bản sao lưu tồn tại.

## 3. Xác nhận repository và trạng thái

``` bash
git rev-parse --show-toplevel
git branch --show-current
git status
```

Kết quả mong đợi của nhánh hiện tại là `main`. Nếu Git vẫn báo
`Unmerged paths` với `instance/site.db`, tiếp tục bước 4.

## 4. Giải quyết conflict bằng cách giữ database trên máy

Chạy:

``` bash
git rm --cached -f instance/site.db
```

`--cached` yêu cầu Git bỏ file khỏi index nhưng giữ file trong working
directory. Không dùng `git rm instance/site.db` vì lệnh đó có thể xóa
file khỏi working directory.

Kiểm tra file vẫn tồn tại:

``` cmd
dir instance\site.db
```

Sau đó:

``` bash
git status
```

Nếu vẫn còn `Unmerged paths`, **dừng lại** và xem lại trạng thái trước
khi commit. Không tự ý dùng `git checkout --theirs`,
`git checkout --ours`, `git reset --hard` hoặc xóa database.

## 5. Ngừng theo dõi database và Python cache

Sau khi conflict đã được giải quyết, kiểm tra nội dung `.gitignore`:

``` cmd
type .gitignore
```

Nội dung đề xuất ở thư mục gốc repository:

``` gitignore
# Python cache
__pycache__/
*.py[cod]

# SQLite database
instance/
*.db

# Virtual environment
.venv/
```

Sau đó bỏ các file đã từng được Git theo dõi khỏi index:

``` bash
git rm -r --cached --ignore-unmatch instance/
git rm -r --cached --ignore-unmatch flaskblog/__pycache__/
git add .gitignore
```

Các lệnh có `--cached` chỉ thay đổi việc theo dõi của Git; chúng không
chủ đích xóa các file khỏi máy.

Kiểm tra:

``` bash
git status
```

Các file trong `instance/` và `__pycache__/` có thể xuất hiện dưới dạng
`deleted` trong phần thay đổi được staged. Đây là cách Git ngừng quản lý
chúng; bản database trong working directory vẫn cần được kiểm tra bằng
`dir instance\site.db`.

## 6. Commit thay đổi `.gitignore` và ngừng theo dõi file sinh ra

Chỉ thực hiện khi `git status` không còn `Unmerged paths`:

``` bash
git commit -m "Stop tracking database and Python cache"
```

Nếu Git trả về `nothing to commit`, không cần tạo commit mới.

## 7. Kiểm tra lịch sử merge

``` bash
git log --oneline --graph --decorate -15
git branch
git status
```

Xác nhận:

-   Nhánh hiện tại là `main`.
-   Các commit từ `develop` đã được merge vào `main`.
-   Không còn conflict.
-   Các thay đổi cần commit đã được commit.

Nếu chưa chắc merge đã hoàn tất, có thể kiểm tra quan hệ giữa hai nhánh:

``` bash
git log --oneline main..develop
```

Nếu lệnh trên còn liệt kê commit, các commit đó chưa có trong lịch sử
`main` (hoặc hai nhánh có lịch sử cần xem xét thêm). Không tự động merge
lại khi chưa xem kết quả.

## 8. Push `main` lên GitHub

Khi đã xác nhận merge hoàn tất và working tree sạch:

``` bash
git push origin main
```

Nếu push bị từ chối vì remote có commit mới, không dùng `--force`. Hãy
xem thông báo lỗi và cập nhật remote một cách an toàn trước.

## 9. Kiểm tra database sau khi hoàn tất

Chạy:

``` bash
python
```

Trong Python REPL:

``` python
from flaskblog import app
from flaskblog.models import User, Post

with app.app_context():
    print("Users:", User.query.count())
    print("Posts:", Post.query.count())
```

Nếu đang dùng đúng database cũ, kết quả dự kiến là:

``` text
Users: 2
Posts: 7
```

Thoát REPL:

``` python
exit()
```

Nếu kết quả khác, dừng lại và kiểm tra cấu hình
`SQLALCHEMY_DATABASE_URI` cùng đường dẫn database đang được ứng dụng sử
dụng. Không chạy `db.create_all()` để cố khôi phục dữ liệu; lệnh đó chỉ
tạo bảng, không phục hồi các bản ghi đã mất.

## 10. Dọn stash -- chỉ làm sau khi xác nhận mọi thứ

Xem danh sách stash:

``` bash
git stash list
```

Không xóa stash chỉ vì đã push thành công. Chỉ xóa một stash cụ thể khi
đã xác nhận:

1.  Database cần giữ đang tồn tại và đọc được.
2.  Ứng dụng chạy đúng.
3.  Các thay đổi trong stash không còn cần thiết.

Nếu quyết định xóa một stash, dùng đúng chỉ số đã kiểm tra, ví dụ:

``` bash
git stash drop "stash@{0}"
```

Không dùng `git stash clear` nếu chưa chắc chắn muốn xóa toàn bộ stash.

------------------------------------------------------------------------

## Quy trình làm việc Git cho các lần sau

### Làm tính năng trên `develop`

``` bash
git switch develop
git pull origin develop
# chỉnh sửa code
git add .
git commit -m "Describe your changes"
git push origin develop
```

### Merge `develop` vào `main`

``` bash
git switch main
git pull origin main
git merge develop
# giải quyết conflict nếu có
git status
git push origin main
```

Chỉ push khi merge đã hoàn tất và không còn conflict.

## Ghi nhớ

-   `git commit`: lưu một phiên bản vào lịch sử Git ở máy local.
-   `git push`: đẩy commit lên remote GitHub.
-   `git merge develop`: đưa lịch sử/thay đổi của `develop` vào nhánh
    hiện tại.
-   `git stash`: cất tạm thay đổi local.
-   `git stash pop`: áp dụng stash và xóa stash nếu áp dụng thành công
    hoàn toàn; nếu conflict, stash thường vẫn được giữ.
-   `.gitignore`: bỏ qua file chưa được Git theo dõi; không tự động
    ngừng theo dõi file đã được commit trước đó.
-   `git rm --cached`: bỏ file khỏi Git index nhưng giữ file trong
    working directory.

**Nguyên tắc an toàn:** luôn sao lưu `instance/site.db` trước khi thao
tác Git; không dùng `git reset --hard`, `git clean -fd`, hoặc force push
khi chưa hiểu rõ tác động.
