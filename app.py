from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp
import os
import threading
from datetime import datetime
import tempfile
import time

app = Flask(__name__)

# Store download status
download_status = {}

def download_youtube_web(url, format_type='mp3', quality='320', download_id=None):
    """Download YouTube video for web interface"""
    # Use temp directory
    output_path = tempfile.mkdtemp()
    
    # Update status
    download_status[download_id] = {
        'status': 'downloading',
        'progress': 0,
        'message': 'Đang khởi tạo...'
    }
    
    # Progress hook
    def progress_hook(d):
        if d['status'] == 'downloading':
            try:
                percent = d.get('_percent_str', '0%').strip()
                download_status[download_id]['progress'] = percent
                download_status[download_id]['message'] = f'Đang tải: {percent}'
            except:
                pass
        elif d['status'] == 'finished':
            download_status[download_id]['message'] = 'Đang chuyển đổi...'
    
    # Configure options
    if format_type == 'mp3':
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': quality,
            }],
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
            'extractor_args': {
                'youtube': {
                    'player_client': ['android_creator', 'android', 'ios', 'mweb'],
                    'skip': ['hls', 'dash', 'translated_subs'],
                    'player_skip': ['webpage', 'configs', 'js'],
                }
            },
            'http_headers': {
                'User-Agent': 'com.google.android.youtube/19.09.37 (Linux; U; Android 11) gzip',
                'Accept': '*/*',
                'Accept-Language': 'en-us,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
            },
            'age_limit': None,
            'geo_bypass': True,
            'nocheckcertificate': True,
            'ignoreerrors': False,
            'socket_timeout': 30,
            'retries': 3,
            'fragment_retries': 3,
            'progress_hooks': [progress_hook],
        }
    else:  # mp4
        if quality == 'best':
            format_str = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        else:
            height = quality.replace('p', '')
            format_str = f'bestvideo[height<={height}][ext=mp4]+bestaudio[ext=m4a]/best[height<={height}][ext=mp4]/best'
        
        ydl_opts = {
            'format': format_str,
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }],
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
            'extractor_args': {
                'youtube': {
                    'player_client': ['android_creator', 'android', 'ios', 'mweb'],
                    'skip': ['hls', 'dash', 'translated_subs'],
                    'player_skip': ['webpage', 'configs', 'js'],
                }
            },
            'http_headers': {
                'User-Agent': 'com.google.android.youtube/19.09.37 (Linux; U; Android 11) gzip',
                'Accept': '*/*',
                'Accept-Language': 'en-us,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
            },
            'age_limit': None,
            'geo_bypass': True,
            'nocheckcertificate': True,
            'ignoreerrors': False,
            'socket_timeout': 30,
            'retries': 3,
            'fragment_retries': 3,
            'merge_output_format': 'mp4',
            'progress_hooks': [progress_hook],
        }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'Unknown')
            
            # Find the downloaded file
            ext = 'mp3' if format_type == 'mp3' else 'mp4'
            filename = f"{title}.{ext}"
            
            # Find actual file in temp directory
            files = os.listdir(output_path)
            actual_file = None
            for f in files:
                if f.endswith(ext):
                    actual_file = os.path.join(output_path, f)
                    filename = f
                    break
            
            if not actual_file:
                raise Exception("File không tìm thấy sau khi tải xuống")
            
            download_status[download_id] = {
                'status': 'completed',
                'progress': '100%',
                'message': f'Hoàn thành: {title}',
                'filename': filename,
                'filepath': actual_file,
                'temp_dir': output_path  # Store temp dir for cleanup
            }
            
    except Exception as e:
        download_status[download_id] = {
            'status': 'error',
            'progress': '0%',
            'message': f'Lỗi: {str(e)}',
            'temp_dir': output_path
        }
        # Clean up on error
        try:
            import shutil
            shutil.rmtree(output_path, ignore_errors=True)
        except:
            pass

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@app.route('/health')
def health():
    """Health check endpoint for monitoring"""
    return jsonify({'status': 'ok', 'service': 'youtube-converter'}), 200

@app.route('/download', methods=['POST'])
def download():
    """Handle download request"""
    data = request.json
    url = data.get('url')
    format_type = data.get('format', 'mp3')
    quality = data.get('quality', '192')
    
    if not url:
        return jsonify({'error': 'URL is required'}), 400
    
    # Generate download ID
    download_id = datetime.now().strftime('%Y%m%d%H%M%S%f')
    
    # Start download in background thread
    thread = threading.Thread(
        target=download_youtube_web,
        args=(url, format_type, quality, download_id)
    )
    thread.start()
    
    return jsonify({'download_id': download_id})

@app.route('/status/<download_id>')
def status(download_id):
    """Get download status"""
    status = download_status.get(download_id, {
        'status': 'not_found',
        'message': 'Download not found'
    })
    return jsonify(status)

@app.route('/download-file/<download_id>')
def download_file(download_id):
    """Download the file and clean up after"""
    status = download_status.get(download_id)
    if not status or status['status'] != 'completed':
        return jsonify({'error': 'File not ready'}), 404
    
    filepath = status.get('filepath')
    if not filepath or not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    filename = status.get('filename')
    temp_dir = status.get('temp_dir')
    
    # Send file and clean up after
    response = send_file(filepath, as_attachment=True, download_name=filename)
    
    # Schedule cleanup after sending
    @response.call_on_close
    def cleanup():
        try:
            # Give some time for download to complete
            time.sleep(2)
            import shutil
            if temp_dir and os.path.exists(temp_dir):
                shutil.rmtree(temp_dir, ignore_errors=True)
            # Remove from status dict
            if download_id in download_status:
                del download_status[download_id]
        except Exception as e:
            print(f"Cleanup error: {e}")
    
    return response

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print("=" * 60)
    print("🌐 GIAO DIỆN WEB YOUTUBE CONVERTER")
    print("=" * 60)
    print(f"Server đang chạy tại: http://0.0.0.0:{port}")
    print(f"Mở trình duyệt và truy cập: http://localhost:{port}")
    print("Nhấn Ctrl+C để dừng server")
    print("=" * 60)
    app.run(debug=False, host='0.0.0.0', port=port)
