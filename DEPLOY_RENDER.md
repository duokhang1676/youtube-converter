# 🚀 Deploy Lên Render.com

## ✨ Ưu điểm Render.com

✅ **Miễn phí vĩnh viễn** - Free tier không giới hạn thời gian  
✅ **HTTPS tự động** - SSL certificate miễn phí  
✅ **Deploy tự động** - Kết nối GitHub, tự động deploy khi push  
✅ **FFmpeg có sẵn** - Không cần config thêm  
✅ **Zero config** - Phát hiện Python app tự động  

⚠️ **Hạn chế:**
- Web service ngủ sau **15 phút** không hoạt động
- Khởi động lại mất **30-60 giây** (lần đầu sau khi ngủ)
- 750 giờ free/tháng (đủ dùng cho cá nhân)

---

## 📋 Chuẩn Bị

### 1. Push Code Lên GitHub

Nếu chưa có repository:

```powershell
# Khởi tạo git
git init

# Add tất cả files
git add .

# Commit
git commit -m "Initial commit"

# Tạo repo trên GitHub rồi push
git branch -M main
git remote add origin https://github.com/username/youtube-converter.git
git push -u origin main
```

### 2. Kiểm Tra Files Cần Thiết

Đảm bảo có các file sau trong repository:

✅ `requirements.txt` - Đã có  
✅ `app.py` - Đã có  
✅ `Procfile` (optional) - Đã có  

---

## 🚀 Các Bước Deploy

### Bước 1: Tạo Tài Khoản Render

1. Truy cập https://render.com
2. Click **"Get Started"**
3. Đăng ký bằng:
   - GitHub (Khuyến nghị - dễ kết nối repo)
   - GitLab
   - Google
   - Email

### Bước 2: Tạo Web Service Mới

1. Sau khi đăng nhập, click **"New +"** (góc trên bên phải)
2. Chọn **"Web Service"**

### Bước 3: Kết Nối Repository

**Cách 1: Qua GitHub (Khuyến nghị)**
1. Click **"Connect GitHub"** (nếu chưa kết nối)
2. Authorize Render truy cập GitHub
3. Chọn repository: `youtube-converter`
4. Click **"Connect"**

**Cách 2: Qua Public Git URL**
- Paste URL: `https://github.com/username/youtube-converter`
- Click **"Continue"**

### Bước 4: Cấu Hình Web Service

Điền thông tin:

**Name:**
```
youtube-converter
```
(hoặc tên bạn muốn - sẽ tạo URL: `youtube-converter.onrender.com`)

**Region:**
```
Singapore (hoặc gần Việt Nam nhất)
```

**Branch:**
```
main
```

**Runtime:**
```
Python 3
```
(Render tự động phát hiện)

**Build Command:**
```
pip install -r requirements.txt
```
(Render tự động điền)

**Start Command:**
```
python app.py
```
hoặc
```
gunicorn app:app
```

**Instance Type:**
```
Free
```

### Bước 5: Environment Variables (Optional)

Không cần thêm gì, nhưng nếu muốn customize:

Click **"Advanced"** → **"Add Environment Variable"**

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `PORT` | `10000` |

*Lưu ý: Render tự động set PORT, không cần thêm*

### Bước 6: Deploy!

1. Click **"Create Web Service"**
2. Render sẽ bắt đầu build:
   - ⏳ Installing dependencies... (1-2 phút)
   - ⏳ Building... 
   - ⏳ Starting service...
3. Đợi đến khi thấy **"Live"** màu xanh ✅

---

## 🌐 Truy Cập App

Sau khi deploy thành công:

**URL:** `https://youtube-converter.onrender.com`
(hoặc tên bạn đặt)

Click vào URL để mở app!

---

## 🔄 Tự Động Deploy Khi Push

Mỗi khi bạn push code mới lên GitHub:

```powershell
git add .
git commit -m "Update feature"
git push origin main
```

→ Render sẽ **tự động deploy** lại! (1-2 phút)

Theo dõi tiến trình trong tab **"Events"** trên Render dashboard.

---

## 🛠️ Xử Lý Lỗi Thường Gặp

### ❌ Build Failed

**Nguyên nhân:** `requirements.txt` sai format

**Giải pháp:**
```powershell
# Tạo lại requirements.txt
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Fix requirements"
git push
```

### ❌ Application Failed to Start

**Nguyên nhân:** PORT không đúng

**Giải pháp:** Kiểm tra [app.py](c:\Users\LENOVO\Desktop\Convert\app.py) có dòng:
```python
port = int(os.environ.get('PORT', 5000))
app.run(debug=False, host='0.0.0.0', port=port)
```

✅ Code của bạn đã có sẵn, không cần sửa!

### ❌ FFmpeg Not Found

**Giải pháp:** Thêm file `render.yaml`:

```yaml
services:
  - type: web
    name: youtube-converter
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python app.py
```

Render sẽ tự động cài FFmpeg!

### ⏰ App Ngủ Sau 15 Phút

Đây là **hạn chế của free tier**, không có cách khắc phục.

**Giải pháp:**
- Chấp nhận đợi 30-60s lần đầu
- Hoặc upgrade lên **Paid plan** ($7/tháng) - không ngủ

**Tip:** Dùng service như **UptimeRobot** để ping app 5 phút/lần → Giữ app thức:
- Truy cập https://uptimerobot.com
- Tạo monitor với URL app của bạn
- Interval: 5 minutes

### 🤖 "Sign in to confirm you're not a bot"

**Nguyên nhân:** YouTube phát hiện bot và yêu cầu xác minh.

**Giải pháp:**
1. **Code đã được cập nhật** để bypass tự động
2. Deploy lại sau khi update code:
   - Settings → Manual Deploy
   - Hoặc: Clear build cache & deploy
3. **Update yt-dlp trên server:**
   - Thêm vào `requirements.txt`:
     ```
     yt-dlp>=2024.3.10
     ```
   - Push code → Render tự động rebuild
4. **Thử lại sau 5-10 phút** (YouTube rate limiting)

**Chi tiết:** Xem [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 📊 Monitoring & Logs

### Xem Logs

1. Vào Render Dashboard
2. Click vào service `youtube-converter`
3. Tab **"Logs"**
4. Xem real-time logs

### Xem Metrics

Tab **"Metrics"**:
- CPU usage
- Memory usage
- Request count
- Response time

---

## ⚙️ Settings Nâng Cao

### Custom Domain

1. Tab **"Settings"**
2. **"Custom Domain"**
3. Add domain của bạn (cần có domain riêng)

### Auto-Deploy

Tắt/Bật auto-deploy:
1. **"Settings"** → **"Build & Deploy"**
2. Toggle **"Auto-Deploy"**

### Health Check Path

Thêm endpoint health check trong [app.py](c:\Users\LENOVO\Desktop\Convert\app.py):

```python
@app.route('/health')
def health():
    return {'status': 'ok'}, 200
```

Sau đó set trong Render:
- **"Settings"** → **"Health & Alerts"**
- **"Health Check Path"**: `/health`

---

## 💰 Chi Phí

| Plan | Giá | Tính Năng |
|------|-----|-----------|
| **Free** | $0 | 750h/tháng, ngủ sau 15 phút |
| **Starter** | $7/tháng | Không ngủ, 400h uptime |
| **Standard** | $25/tháng | 1GB RAM, không giới hạn |

**Khuyến nghị:** Dùng Free tier cho test/demo, upgrade nếu cần production.

---

## 🔐 Bảo Mật

### Environment Secrets

Nếu có API keys:

1. **"Environment"** → **"Secret Files"**
2. Thêm `.env` file
3. Load trong code:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Rate Limiting

Thêm vào [app.py](c:\Users\LENOVO\Desktop\Convert\app.py):

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["100 per day", "10 per hour"]
)
```

Install:
```
pip install flask-limiter
```

---

## 🎯 So Sánh Với Railway

| Tính Năng | Render (Free) | Railway (Free) |
|-----------|---------------|----------------|
| Giá | Miễn phí mãi | $5 credit/tháng |
| Uptime | 750h/tháng | 500h/tháng |
| Sleep | Sau 15 phút | Không |
| Build Speed | Trung bình | Nhanh |
| FFmpeg | Có sẵn | Có sẵn |
| HTTPS | Có | Có |
| Custom Domain | Có | Có (Paid) |

**Kết luận:** 
- **Render** tốt cho demo/hobby projects (miễn phí lâu dài)
- **Railway** tốt hơn cho production (không ngủ, nhanh hơn)

---

## 📝 Checklist Deploy

- [ ] Push code lên GitHub
- [ ] Tạo tài khoản Render.com
- [ ] Tạo Web Service mới
- [ ] Connect repository
- [ ] Config: Python 3, `python app.py`
- [ ] Click "Create Web Service"
- [ ] Đợi build xong (2-3 phút)
- [ ] Test URL: `https://your-app.onrender.com`
- [ ] ✅ Done!

---

## 🎉 Kết Luận

Deploy lên Render rất đơn giản:
1. Push GitHub
2. Connect Render
3. Deploy!

**Không cần:**
- ❌ Config phức tạp
- ❌ Cài FFmpeg thủ công
- ❌ Setup server

**Chỉ cần:**
- ✅ Code Python
- ✅ requirements.txt
- ✅ GitHub account

Chúc bạn deploy thành công! 🚀

---

**Cần hỗ trợ?**
- Render Docs: https://render.com/docs
- Community: https://community.render.com
