# 🔧 Xử Lý Lỗi YouTube Converter

## 🚨 Lỗi Phổ Biến

### 1. ❌ "Sign in to confirm you're not a bot"

**Lỗi đầy đủ:**
```
ERROR: [youtube] XXXXXXXXX: Sign in to confirm you're not a bot. 
Use --cookies-from-browser or --cookies for the authentication.
```

**Nguyên nhân:**
YouTube phát hiện requests từ bot/script và yêu cầu xác minh.

**✅ Giải pháp (đã implement trong code):**

Code đã được cập nhật với:
- ✅ Multiple player clients (android, ios, web)
- ✅ User-Agent giả lập Chrome browser
- ✅ HTTP headers đầy đủ
- ✅ Geo bypass
- ✅ Age limit bypass

**Nếu vẫn gặp lỗi:**

1. **Cập nhật yt-dlp lên version mới nhất:**
```bash
pip install -U yt-dlp
```

2. **Restart web server:**
```bash
# Ctrl+C để dừng
python app.py
```

3. **Trên Render.com:**
- Vào Dashboard → Settings
- Click "Manual Deploy" → "Clear build cache & deploy"

4. **Thử lại sau 5-10 phút** (YouTube có rate limiting)

5. **Thử video khác** để xác định vấn đề

---

### 2. ❌ "This video is not available"

**Nguyên nhân:**
- Video riêng tư/đã xóa
- Video bị giới hạn vùng địa lý
- Video yêu cầu đăng nhập
- Video có age restriction

**✅ Giải pháp:**

1. **Kiểm tra video có mở được trong trình duyệt không**

2. **Cập nhật yt-dlp:**
```bash
pip install -U yt-dlp
```

3. **Thử video công khai khác**

4. **Kiểm tra URL đúng format:**
```
✅ https://www.youtube.com/watch?v=VIDEO_ID
✅ https://youtu.be/VIDEO_ID
❌ https://www.youtube.com/shorts/VIDEO_ID (chưa hỗ trợ tốt)
```

---

### 3. ❌ FFmpeg not found

**Lỗi:**
```
ERROR: ffmpeg not found. Please install ffmpeg.
```

**✅ Giải pháp Local (Windows):**

```powershell
# Cách 1: Dùng winget
winget install FFmpeg

# Cách 2: Dùng chocolatey
choco install ffmpeg

# Cách 3: Tải về thủ công
```

Tải từ: https://ffmpeg.org/download.html

**Sau khi cài:**
1. Restart terminal
2. Test: `ffmpeg -version`
3. Nếu không nhận, thêm vào PATH

**✅ Giải pháp trên Render/Railway:**

FFmpeg đã được cài tự động, không cần làm gì!

---

### 4. ❌ Module not found

**Lỗi:**
```
ModuleNotFoundError: No module named 'yt_dlp'
ModuleNotFoundError: No module named 'flask'
```

**✅ Giải pháp:**

```bash
# Cài tất cả dependencies
pip install -r requirements.txt

# Hoặc cài từng package
pip install flask yt-dlp
```

**Trên server:**
- Đảm bảo `requirements.txt` có đầy đủ:
```
flask
yt-dlp
gunicorn
```

---

### 5. ❌ Port Already in Use

**Lỗi:**
```
OSError: [Errno 48] Address already in use
```

**✅ Giải pháp:**

**Windows:**
```powershell
# Tìm process đang dùng port 5000
netstat -ano | findstr :5000

# Kill process (thay PID)
taskkill /PID <PID> /F
```

**Hoặc đổi port:**
```python
# file app.py
app.run(debug=False, host='0.0.0.0', port=5001)  # đổi sang 5001
```

---

### 6. ❌ Download Timeout

**Lỗi:**
```
ERROR: unable to download video data: <urlopen error timed out>
```

**Nguyên nhân:**
- Mạng chậm
- Video quá lớn
- Server timeout

**✅ Giải pháp:**

1. **Kiểm tra kết nối internet**

2. **Thử video ngắn hơn** (< 10 phút)

3. **Chọn quality thấp hơn** (360p thay vì 1080p)

4. **Trên Render free tier:**
   - Có giới hạn CPU/RAM
   - Thử video ngắn, quality thấp

---

### 7. ❌ Build Failed (Deployment)

**Lỗi trên Render/Railway:**
```
Error: Failed to build application
```

**✅ Giải pháp:**

1. **Kiểm tra requirements.txt:**
```txt
flask
yt-dlp
gunicorn
```

2. **Kiểm tra Procfile:**
```
web: python app.py
```

3. **Kiểm tra Python version:**
```txt
# runtime.txt
python-3.11.0
```

4. **Xem logs để tìm lỗi cụ thể:**
- Render: Dashboard → Logs
- Railway: Deployment → Build Logs

---

### 8. ❌ Server Crashed / 500 Error

**✅ Giải pháp:**

1. **Xem logs:**
```bash
# Local
python app.py
# Xem console output

# Render
Dashboard → Logs tab
```

2. **Kiểm tra lỗi trong code:**
- Syntax error
- Missing import
- File permission

3. **Test local trước:**
```bash
python app.py
# Mở http://localhost:5000
# Test download
```

4. **Restart service:**
- Render: Settings → Manual Deploy
- Railway: Redeploy

---

## 🎯 Best Practices

### ✅ Để Tránh Lỗi

1. **Luôn cập nhật yt-dlp:**
```bash
pip install -U yt-dlp
```

2. **Test local trước khi deploy:**
```bash
python app.py
# Test đầy đủ tính năng
```

3. **Sử dụng video công khai để test**

4. **Chọn quality phù hợp:**
- MP3: 192-320 kbps
- MP4: 720p (tối ưu speed vs quality)

5. **Kiểm tra logs thường xuyên**

6. **Backup code thường xuyên:**
```bash
git add .
git commit -m "Update"
git push
```

---

## 📊 Debugging Tips

### Kiểm Tra Logs

**Local:**
```bash
python app.py
# Xem output trong terminal
```

**Render:**
1. Dashboard → Service
2. Tab "Logs"
3. Filter: "Errors" hoặc "All"

**Railway:**
1. Project → Deployment
2. "View Logs"

### Test Specific Video

```python
# Test trong Python console
import yt_dlp

url = "https://www.youtube.com/watch?v=VIDEO_ID"

ydl_opts = {
    'format': 'bestaudio/best',
    'quiet': False,  # Show all output
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    print(info['title'])
```

### Kiểm Tra yt-dlp Version

```bash
python -c "import yt_dlp; print(yt_dlp.version.__version__)"
```

### Kiểm Tra FFmpeg

```bash
ffmpeg -version
```

---

## 🆘 Vẫn Gặp Lỗi?

### 1. Check GitHub Issues

yt-dlp issues: https://github.com/yt-dlp/yt-dlp/issues

Tìm xem có ai gặp lỗi tương tự không.

### 2. Update Dependencies

```bash
pip install -U yt-dlp flask
```

### 3. Clear Cache

```bash
# Clear pip cache
pip cache purge

# Reinstall
pip uninstall yt-dlp flask
pip install yt-dlp flask
```

### 4. Rebuild from Scratch

```bash
# Xóa virtual environment (nếu có)
rm -rf venv

# Tạo mới
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Cài lại
pip install -r requirements.txt
```

---

## 📞 Hỗ Trợ

- **yt-dlp**: https://github.com/yt-dlp/yt-dlp/issues
- **Flask**: https://flask.palletsprojects.com/
- **Render**: https://render.com/docs
- **Railway**: https://docs.railway.app/

---

**Lưu ý:** YouTube thường xuyên thay đổi cách hoạt động. Nếu có lỗi mới, hãy cập nhật yt-dlp lên version mới nhất!

```bash
pip install -U yt-dlp
```
