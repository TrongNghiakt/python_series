# GIT WORKFLOW – FLASK BLOG

## Hướng dẫn quản lý nhánh `main` và `develop`

Tài liệu hướng dẫn cách đồng bộ code giữa hai nhánh `main` và `develop`, xử lý conflict, bảo vệ database SQLite và duy trì repository sạch trên GitHub.

---

# 1. Tổng quan Git Workflow

Trong project Flask Blog, sử dụng hai nhánh chính:

| Nhánh     | Mục đích                                            |
| --------- | --------------------------------------------------- |
| `main`    | Chứa phiên bản chính thức, ổn định                  |
| `develop` | Chứa code đang phát triển, thử nghiệm tính năng mới |

### Hai thao tác merge quan trọng

**Trường hợp 1: Merge `develop` vào `main`**

Đưa các tính năng đã hoàn thiện từ `develop` lên `main`.

```bash
git switch main
git merge develop
```

**Trường hợp 2: Merge `main` vào `develop`**

Đồng bộ những thay đổi mới nhất từ `main` trở lại `develop`.

```bash
git switch develop
git merge origin/main
```

### Sơ đồ tổng quan

```text
                 DEVELOP
                    |
          Phát triển tính năng
                    |
              Test & Fix Bug
                    |
                    v
                  MAIN
                    |
           Phiên bản ổn định
                    |
                    v
          Đồng bộ ngược về develop
```

---

# 2. Kiểm tra trạng thái Repository

Trước khi thực hiện bất kỳ thao tác merge nào, mở terminal tại thư mục project:

```cmd
cd /d D:\python_learning\Flask_Blog
```

Kiểm tra thông tin:

```bash
git rev-parse --show-toplevel
git branch -vv
git status
git stash list
```

Các thông tin cần xác nhận:

- Đang đứng trên nhánh nào.
- Nhánh local có commit chưa push hay không.
- Có file đang thay đổi chưa commit hay không.
- Có conflict chưa giải quyết hay không.
- Có stash cũ cần giữ lại hay không.

**Lưu ý:** Không merge khi repository đang có conflict chưa được giải quyết.

---

# 3. Merge `develop` vào `main`

Đây là quy trình đưa code đã hoàn thiện từ nhánh phát triển lên nhánh chính thức.

### Bước 1: Chuyển sang main

```bash
git switch main
```

### Bước 2: Cập nhật main từ GitHub

```bash
git fetch origin
git pull origin main
```

### Bước 3: Merge develop vào main

```bash
git merge develop
```

Nếu không có conflict, Git sẽ hoàn thành quá trình merge.

### Bước 4: Push main lên GitHub

```bash
git push origin main
```

### Quy trình đầy đủ

```bash
git switch main
git fetch origin
git pull origin main
git merge develop
git push origin main
```

---

# 4. Merge `main` vào `develop`

Thực hiện khi `main` có những thay đổi mới mà `develop` chưa được cập nhật.

Ví dụ:

- Sửa lỗi trực tiếp trên `main`.
- Cập nhật cấu hình project.
- Thêm tính năng hoặc thay đổi đã được kiểm thử.
- Đồng bộ các commit mới từ thành viên khác.

### Bước 1: Chuyển sang develop

```bash
git switch develop
```

### Bước 2: Lấy thông tin mới nhất từ remote

```bash
git fetch origin
```

### Bước 3: Merge main vào develop

```bash
git merge origin/main
```

### Bước 4: Push develop lên GitHub

```bash
git push origin develop
```

### Quy trình đầy đủ

```bash
git switch develop
git fetch origin
git merge origin/main
git push origin develop
```

**Giải thích:**

- `git fetch origin`: Lấy thông tin commit mới từ remote.
- `git merge origin/main`: Tích hợp thay đổi từ main vào develop.
- `git push origin develop`: Đẩy develop đã cập nhật lên GitHub.

---

# 5. Xử lý Conflict khi Merge

Conflict xảy ra khi Git không thể tự động kết hợp những thay đổi trên cùng một phần nội dung của file.

### Bước 1: Kiểm tra file bị conflict

```bash
git status
```

### Bước 2: Mở file và xử lý conflict

Ví dụ:

```python
<<<<<<< HEAD
SECRET_KEY = 'old_value'
=======
SECRET_KEY = os.environ.get('SECRET_KEY')
>>>>>>> origin/main
```

Ý nghĩa:

- `HEAD`: Nội dung từ nhánh hiện tại.
- `=======`: Phân cách hai phiên bản.
- `origin/main`: Nội dung từ nhánh được merge vào.

Chọn nội dung phù hợp, xóa các dấu đánh dấu conflict và lưu file.

### Bước 3: Đánh dấu đã xử lý

```bash
git add .
```

### Bước 4: Hoàn tất merge

Nếu Git đang chờ merge commit:

```bash
git commit
```

### Bước 5: Push lên GitHub

```bash
git push origin develop
```

Thay `develop` bằng `main` nếu bạn đang merge vào main.

**Lưu ý:** Không sử dụng `git reset --hard` hoặc force push khi chưa hiểu rõ hậu quả.

---

# 6. Quản lý Database SQLite và Python Cache

Project Flask Blog sử dụng SQLite:

```text
Flask_Blog/
│
├── instance/
│   └── site.db
│
└── flaskblog/
    └── __pycache__/
```

Các file này không nên được đưa lên GitHub.

### Bước 1: Sao lưu database

```cmd
copy instance\site.db instance\site_backup.db
```

Kiểm tra:

```cmd
dir instance\site.db
dir instance\site_backup.db
```

Chỉ tiếp tục khi đã xác nhận bản sao lưu tồn tại.

### Bước 2: Cấu hình `.gitignore`

```gitignore
# Python cache
__pycache__/
*.py[cod]

# SQLite database
instance/
*.db

# Virtual environment
.venv/

# Environment variables
.env
.env.*
```

Nếu sử dụng file `cmd_profile.bat` chứa thông tin bí mật, hãy thêm:

```gitignore
cmd_profile.bat
```

### Bước 3: Ngừng theo dõi file đã được Git quản lý

```bash
git rm -r --cached --ignore-unmatch instance/
git rm -r --cached --ignore-unmatch flaskblog/__pycache__/
```

Thêm `.gitignore`:

```bash
git add .gitignore
```

### Bước 4: Kiểm tra và commit

```bash
git status
git commit -m "Stop tracking database and Python cache"
```

Các lệnh `git rm --cached` chỉ bỏ file khỏi Git index, không chủ đích xóa file trên máy.

---

# 7. Kiểm tra Database sau khi Merge

Chạy Python REPL:

```bash
python
```

Kiểm tra dữ liệu:

```python
from flaskblog import app
from flaskblog.models import User, Post

with app.app_context():
    print("Users:", User.query.count())
    print("Posts:", Post.query.count())
```

Kết quả mong đợi nếu đang sử dụng đúng database cũ:

```text
Users: 2
Posts: 7
```

Thoát Python:

```python
exit()
```

Nếu kết quả khác, kiểm tra `SQLALCHEMY_DATABASE_URI` và đường dẫn database đang sử dụng.

Không chạy `db.create_all()` với mục đích khôi phục dữ liệu đã mất. Lệnh này không phục hồi các bản ghi đã xóa.

---

# 8. Quản lý Git Stash

Kiểm tra stash:

```bash
git stash list
```

Xem nội dung stash:

```bash
git stash show -p "stash@{0}"
```

Áp dụng stash nhưng giữ lại bản stash:

```bash
git stash apply "stash@{0}"
```

Chỉ xóa stash khi đã xác nhận không còn cần dữ liệu bên trong:

```bash
git stash drop "stash@{0}"
```

**Lưu ý:**

- `git stash`: Cất thay đổi tạm thời.
- `git stash apply`: Áp dụng stash nhưng giữ lại stash.
- `git stash pop`: Áp dụng stash và xóa stash nếu thành công.
- `git stash drop`: Xóa một stash.
- `git stash clear`: Xóa toàn bộ stash.

Không chạy `git stash pop` lặp lại khi stash trước đó đang có conflict.

---

# 9. Quy trình Git chuẩn cho Flask Blog

## 9.1. Phát triển tính năng trên develop

```bash
git switch develop
git pull origin develop

# Chỉnh sửa code

git add .
git commit -m "Add new feature"
git push origin develop
```

## 9.2. Đưa code develop lên main

```bash
git switch main
git pull origin main
git merge develop
git push origin main
```

## 9.3. Đồng bộ main trở lại develop

```bash
git switch develop
git fetch origin
git merge origin/main
git push origin develop
```

---

# 10. Các lệnh Git cần ghi nhớ

| Lệnh                        | Chức năng                      |
| --------------------------- | ------------------------------ |
| `git status`                | Kiểm tra trạng thái repository |
| `git branch`                | Xem danh sách nhánh            |
| `git switch`                | Chuyển nhánh                   |
| `git fetch`                 | Lấy thông tin từ remote        |
| `git pull`                  | Fetch và tích hợp thay đổi     |
| `git merge`                 | Hợp nhất nhánh                 |
| `git add`                   | Đưa thay đổi vào staging       |
| `git commit`                | Lưu commit local               |
| `git push`                  | Đẩy commit lên remote          |
| `git stash`                 | Cất thay đổi tạm thời          |
| `git log --oneline --graph` | Xem lịch sử commit             |

---

# 11. Nguyên tắc an toàn

1. Luôn sao lưu `instance/site.db` trước khi thao tác có nguy cơ ảnh hưởng đến database.
2. Không merge khi repository còn conflict chưa giải quyết.
3. Không sử dụng `git reset --hard` nếu chưa hiểu rõ tác động.
4. Không sử dụng `git push --force` để xử lý lỗi push thông thường.
5. Không commit database, Python cache, virtual environment hoặc thông tin bí mật.
6. Kiểm tra `git status` trước và sau mỗi lần merge.
7. Giữ lại stash cho đến khi xác nhận các thay đổi đã được bảo toàn.

**Kết luận:** `develop` dùng để phát triển và kiểm thử; `main` dùng để lưu phiên bản ổn định. Sau khi merge `develop` vào `main`, nên đồng bộ ngược `main` về `develop` để hai nhánh không bị lệch lịch sử.
