# Triển khai English Mastery miễn phí trên GitHub (Web/PWA + Android APK)

Dự án đã được cấu hình sẵn 2 quy trình tự động bằng **GitHub Actions**:
1. **GitHub Pages (`.github/workflows/deploy-pages.yml`)**: Tự động kiểm thử, build bản Web/PWA đầy đủ **141 bài học + 8.739 từ vựng** (chạy 100% không cần server) và xuất bản công khai tại `https://<ten-github>.github.io/<ten-repo>/`.
2. **Android APK Releases (`.github/workflows/build-android-apk.yml`)**: Tự động biên dịch file cài đặt Android `.apk` mỗi khi bạn gắn thẻ phiên bản (ví dụ `v1.1.0`) và đính kèm công khai vào mục **Releases** để ai cũng có thể tải về điện thoại Android.

---

## Các bước đưa lên GitHub (chỉ mất ~2 phút)

### Bước 1: Tạo Repository công khai (Public) trên GitHub
1. Truy cập https://github.com/new
2. Đặt tên repo (ví dụ: `english-mastery`), chọn **Public** (để GitHub Pages miễn phí và ai cũng truy cập được).
3. **Không** tích "Add a README" hay ".gitignore" (vì dự án đã có sẵn). Bấm **Create repository**.

### Bước 2: Đẩy mã nguồn từ máy lên GitHub
Chạy các lệnh sau ngay tại thư mục gốc dự án (`/home/dawnwushuang/MASTER-ENG`):

```bash
git checkout -b main
git add .
git commit -m "Release English Mastery v1.1.0 (Web PWA + Android APK)"
git remote add origin https://github.com/<TEN_GITHUB_CUA_BAN>/<TEN_REPO>.git
git push -u origin main
```

### Bước 3: Bật GitHub Pages (chỉ làm 1 lần duy nhất)
1. Vào repo trên GitHub → **Settings** → **Pages** (thanh menu bên trái).
2. Ở mục **Build and deployment → Source**, chọn **GitHub Actions**.
3. Chuyển sang tab **Actions** → workflow **Deploy Web & PWA to GitHub Pages** sẽ tự chạy (hoặc bấm **Run workflow**).
4. Sau ~1–2 phút, trang Web của bạn sẽ hoạt động công khai tại:
   `https://<TEN_GITHUB_CUA_BAN>.github.io/<TEN_REPO>/`

### Bước 4: Tự động phát hành file Android APK lên GitHub Releases
Để mọi người có thể bấm nút **"Tải App Android (.apk)"** ngay trên Web và tải file cài đặt:

```bash
git tag v1.1.0
git push origin v1.1.0
```

GitHub Actions sẽ tự động biên dịch file `EnglishMastery-v1.1.0-offline.apk` và đăng lên trang **Releases** của repo!

---

## Lưu ý về dữ liệu người học trên GitHub Pages
- Mỗi người truy cập trang Web đều có không gian học riêng lưu trực tiếp trên trình duyệt/điện thoại của họ (`localStorage` + `IndexedDB`), không cần đăng ký tài khoản, không tốn chi phí server.
- Người học có thể vào **Cài đặt → Xuất / Khôi phục JSON** để chuyển tiến độ học qua lại giữa Web và ứng dụng Android.
