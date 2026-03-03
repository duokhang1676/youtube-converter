# 🚀 Deploy Nhanh Lên Railway.app

## Bước 1: Chuẩn Bị

1. **Tạo tài khoản GitHub** (nếu chưa có): https://github.com
2. **Tạo repository mới** và push code lên:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/username/youtube-converter.git
git push -u origin main
```

## Bước 2: Deploy Lên Railway

1. Truy cập: https://railway.app
2. Click **"Login"** → Đăng nhập bằng GitHub
3. Click **"New Project"**
4. Chọn **"Deploy from GitHub repo"**
5. Chọn repository `youtube-converter` của bạn
6. Railway sẽ tự động:
   - Phát hiện Flask app
   - Cài đặt FFmpeg
   - Build và deploy

## Bước 3: Lấy URL

1. Sau khi deploy xong, click vào project
2. Vào tab **"Settings"**
3. Click **"Generate Domain"**
4. Copy URL (ví dụ: `https://youtube-converter-production.up.railway.app`)

## Bước 4: Sử Dụng

Mở URL trong trình duyệt và bắt đầu tải video!

---

## 💰 Free Tier

- **$5 credit/tháng** miễn phí
- **500 giờ uptime/tháng**
- Đủ cho sử dụng cá nhân

---

## 🔧 Troubleshooting

### Build failed?

Kiểm tra:
- `requirements.txt` có đúng format
- `Procfile` có đúng nội dung
- `railway.json` có đúng config

### App crashes?

Xem logs trong Railway dashboard:
1. Click vào deployment
2. Xem tab "Deploy Logs"
3. Kiểm tra lỗi

---

## ⚡ Nhanh Hơn: Deploy Trực Tiếp

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template)

Click button trên và Railway sẽ tự động fork + deploy!

---

Chúc bạn deploy thành công! 🎉
