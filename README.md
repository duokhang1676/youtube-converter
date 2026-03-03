# YouTube to MP3/MP4 Converter - Web Interface

## 📋 Tính năng

✅ Tải video YouTube về MP3 (Audio)
✅ Tải video YouTube về MP4 (Video) 
✅ Chọn chất lượng tùy chỉnh
✅ Giao diện web đẹp và dễ sử dụng
✅ Theo dõi tiến trình tải xuống real-time
✅ Tự động tải file về máy (không lưu trên server)
✅ Tự động xóa file tạm sau khi tải xong

## 🚀 Cài đặt và Sử dụng

### 1. Cài đặt thư viện Python

```powershell
pip install flask yt-dlp
```

### 2. Cài đặt FFmpeg (Bắt buộc)

Tải và cài đặt FFmpeg từ: https://ffmpeg.org/download.html

Hoặc dùng winget:
```powershell
winget install FFmpeg
```

### 3. Chạy Web App

```powershell
python app.py
```

### 4. Mở trình duyệt

Truy cập: **http://localhost:5000**

## � Deploy Lên Internet

Xem hướng dẫn chi tiết: [DEPLOYMENT.md](DEPLOYMENT.md)

**Deploy nhanh:**
- 🚂 **Railway.app**: [DEPLOY_RAILWAY.md](DEPLOY_RAILWAY.md)
- 🎨 **Render.com**: [DEPLOY_RENDER.md](DEPLOY_RENDER.md)

### Các Nền Tảng Hỗ Trợ:
- ⭐ **Railway.app** - Khuyến nghị (Miễn phí $5/tháng, không ngủ)
- 🎨 **Render.com** - Free tier vĩnh viễn (ngủ sau 15 phút)
- 🐍 **PythonAnywhere** - Miễn phí, không giới hạn thời gian
- 🌊 **DigitalOcean** - $200 credit/60 ngày
- 🐳 **Docker** - Deploy lên bất kỳ cloud nào

## �📱 Giao diện CMD (Cũ)

Nếu muốn dùng giao diện dòng lệnh:

```powershell
python convert-ytb-mp3.py
```

## 🎯 Chất lượng hỗ trợ

### MP3 (Audio)
- 128 kbps - Dung lượng nhỏ
- 192 kbps - Cân bằng
- 320 kbps - Chất lượng cao (Mặc định)

### MP4 (Video)
- 360p - Dung lượng nhỏ
- 480p - Tiêu chuẩn
- 720p HD - Chất lượng tốt
- 1080p Full HD - Chất lượng cao
- Best - Tốt nhất có sẵn (Mặc định)

## 📂 Cấu trúc thư mục

```
Convert/
├── app.py              # Web application
├── convert-ytb-mp3.py  # CLI application
├── requirements.txt    # Dependencies
├── README.md           # Documentation
├── .gitignore          # Git ignore file
└── templates/
    └── index.html      # Web interface
```

**Lưu ý:** File tải về sẽ tự động vào thư mục Downloads của trình duyệt, không lưu trên server.

## ⚠️ Lưu ý

- Đảm bảo đã cài đặt FFmpeg
- Kết nối internet ổn định
- File sẽ tự động tải về trình duyệt của bạn
- File tạm trên server sẽ tự động xóa sau khi tải xong
- Một số video có thể bị giới hạn tải xuống do chính sách YouTube

## 🛠️ Xử lý lỗi

**Xem hướng dẫn chi tiết:** [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**Lỗi: "Sign in to confirm you're not a bot"**
- ✅ Code đã được cập nhật để bypass tự động
- Cập nhật yt-dlp: `pip install -U yt-dlp`
- Nếu vẫn lỗi, thử lại sau vài phút

**Lỗi: "This video is not available"**
- Cập nhật yt-dlp: `pip install -U yt-dlp`
- Video có thể bị giới hạn vùng hoặc riêng tư
- Thử video khác để kiểm tra

**Lỗi: FFmpeg not found**
- Cài đặt FFmpeg: `winget install FFmpeg`
- Thêm FFmpeg vào PATH (Windows)
- Restart terminal sau khi cài

---
Phát triển với ❤️ bằng Python + Flask + yt-dlp
