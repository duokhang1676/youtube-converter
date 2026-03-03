# 🚀 Hướng Dẫn Deploy YouTube Converter

## 📋 Các Nền Tảng Deploy Miễn Phí

### 1. ⭐ Railway.app (Khuyến nghị)

**Ưu điểm:**
- ✅ Miễn phí $5 credit/tháng
- ✅ Hỗ trợ FFmpeg sẵn
- ✅ Deploy tự động qua GitHub
- ✅ Dễ sử dụng nhất

**Cách deploy:**

1. Tạo file `railway.json`:
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python app.py",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

2. Tạo file `Procfile`:
```
web: python app.py
```

3. Cập nhật `app.py` (dòng cuối):
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
```

4. Push code lên GitHub
5. Truy cập https://railway.app
6. Đăng nhập bằng GitHub
7. Click "New Project" → "Deploy from GitHub repo"
8. Chọn repository của bạn
9. Railway sẽ tự động deploy!

---

### 2. 🎨 Render.com

**Ưu điểm:**
- ✅ Free tier không giới hạn thời gian
- ✅ Tự động build
- ✅ HTTPS miễn phí

**Hạn chế:**
- ⚠️ Free tier ngủ sau 15 phút không hoạt động
- ⚠️ Khởi động chậm (30-60s khi thức dậy)

**Cách deploy:**

1. Tạo file `render.yaml`:
```yaml
services:
  - type: web
    name: youtube-converter
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "python app.py"
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

2. Thêm vào `requirements.txt`:
```
flask
yt-dlp
gunicorn
```

3. Cập nhật `app.py`:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
```

4. Truy cập https://render.com
5. Tạo "New Web Service"
6. Connect GitHub repository
7. Deploy!

---

### 3. 🐍 PythonAnywhere

**Ưu điểm:**
- ✅ Miễn phí vĩnh viễn
- ✅ Không ngủ
- ✅ Dễ setup

**Hạn chế:**
- ⚠️ Cần cài FFmpeg thủ công
- ⚠️ CPU giới hạn
- ⚠️ Chỉ HTTP (không HTTPS trên free)

**Cách deploy:**

1. Tạo tài khoản tại https://www.pythonanywhere.com
2. Mở Bash console
3. Clone repository:
```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

4. Tạo virtual environment:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. Vào tab "Web" → "Add a new web app"
6. Chọn "Manual configuration" → Python 3.10
7. Set source code: `/home/yourusername/your-repo`
8. Set WSGI file:
```python
import sys
path = '/home/yourusername/your-repo'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

---

### 4. 🔷 Vercel (Serverless)

**Hạn chế:**
- ❌ KHÔNG khuyến nghị cho app này
- ❌ Timeout 10s (quá ngắn cho download video)
- ❌ Không hỗ trợ FFmpeg tốt

---

### 5. 🌊 DigitalOcean App Platform

**Ưu điểm:**
- ✅ $200 credit cho 60 ngày
- ✅ Performance tốt
- ✅ Full control

**Cách deploy:**

1. Tạo file `app.yaml`:
```yaml
name: youtube-converter
services:
- name: web
  environment_slug: python
  github:
    repo: your-username/your-repo
    branch: main
  run_command: python app.py
  envs:
  - key: PORT
    value: "8080"
```

2. Truy cập https://cloud.digitalocean.com/apps
3. Create App → GitHub
4. Select repository
5. Deploy!

---

### 6. 🐳 Docker + Nhiều Nền Tảng

Tạo file `Dockerfile`:

```dockerfile
FROM python:3.11-slim

# Install FFmpeg
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

Sau đó deploy lên:
- Google Cloud Run
- AWS ECS
- Azure Container Apps
- Fly.io

---

## 🏆 Khuyến Nghị

### Cho Sử Dụng Cá Nhân:
**Railway.app** - Dễ nhất, miễn phí, performance tốt

### Cho Production:
**DigitalOcean** hoặc **Google Cloud Run** - Ổn định, scalable

### Cho Demo/Testing:
**Render.com** - Miễn phí mãi mãi (dù có ngủ)

---

## ⚙️ Các File Cần Thêm Cho Deploy

### 1. Procfile (cho Heroku-style platforms)
```
web: python app.py
```

### 2. runtime.txt (chỉ định Python version)
```
python-3.11.0
```

### 3. .dockerignore (nếu dùng Docker)
```
__pycache__
*.pyc
.git
.gitignore
README.md
venv/
env/
```

### 4. Cập nhật app.py cho production

Thêm vào đầu file:
```python
import os
```

Thay đổi phần cuối:
```python
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
```

---

## 🔒 Lưu Ý Bảo Mật

1. **Rate Limiting**: Thêm giới hạn request để tránh abuse
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["10 per minute"]
)
```

2. **CORS**: Nếu cần cho phép truy cập từ domain khác
```python
from flask_cors import CORS
CORS(app)
```

3. **Environment Variables**: Không hardcode thông tin nhạy cảm

---

## 📊 Chi Phí Ước Tính

| Nền tảng | Free Tier | Giới Hạn | Sau Khi Hết Free |
|----------|-----------|----------|------------------|
| Railway | $5/tháng | 500h uptime | $0.000231/min |
| Render | Miễn phí | Ngủ sau 15min | $7/tháng |
| PythonAnywhere | Miễn phí | CPU limited | $5/tháng |
| DigitalOcean | $200/60 ngày | Không | $5/tháng |
| Fly.io | Miễn phí | 3 apps | $1.94/tháng |

---

## 🚨 Lưu Ý Quan Trọng

⚠️ **YouTube Terms of Service**: Tải video YouTube có thể vi phạm ToS. App này chỉ nên dùng cho mục đích học tập/cá nhân.

⚠️ **Bandwidth**: Video download tốn nhiều bandwidth. Chọn server có giới hạn phù hợp.

⚠️ **Storage**: Nhớ xóa file tạm để tránh tốn storage (đã implement trong code).

---

Bạn muốn hướng dẫn chi tiết cho nền tảng nào?
