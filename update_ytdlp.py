# Script để update yt-dlp và test
# Chạy: python update_ytdlp.py

import subprocess
import sys

def update_ytdlp():
    """Update yt-dlp to latest version"""
    print("=" * 60)
    print("🔄 Đang cập nhật yt-dlp...")
    print("=" * 60)
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-U", "yt-dlp"])
        print("\n✅ Cập nhật thành công!")
        
        # Show version
        import yt_dlp
        print(f"📦 Version hiện tại: {yt_dlp.version.__version__}")
        
    except Exception as e:
        print(f"\n❌ Lỗi: {e}")
        return False
    
    return True

def test_download():
    """Test download a sample video"""
    print("\n" + "=" * 60)
    print("🧪 Test download video mẫu...")
    print("=" * 60)
    
    test_url = input("\nNhập YouTube URL để test (Enter = skip): ").strip()
    
    if not test_url:
        print("⏭️ Bỏ qua test")
        return
    
    import yt_dlp
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': False,
        'no_warnings': False,
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'ios', 'web'],
                'skip': ['hls', 'dash', 'translated_subs'],
            }
        },
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        },
        'age_limit': None,
        'geo_bypass': True,
        'nocheckcertificate': True,
        'extract_flat': True,  # Chỉ lấy info, không download
    }
    
    try:
        print("\n⏳ Đang kiểm tra video...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(test_url, download=False)
            print(f"\n✅ Video hợp lệ!")
            print(f"📺 Tiêu đề: {info.get('title', 'Unknown')}")
            print(f"👤 Kênh: {info.get('uploader', 'Unknown')}")
            print(f"⏱️ Thời lượng: {info.get('duration', 0)} giây")
            
    except Exception as e:
        print(f"\n❌ Lỗi test: {e}")

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║           🔧 YT-DLP UPDATE & TEST UTILITY                  ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # Update yt-dlp
    if update_ytdlp():
        # Test download
        test = input("\n🧪 Bạn có muốn test download không? (y/n): ").strip().lower()
        if test == 'y':
            test_download()
    
    print("\n" + "=" * 60)
    print("✨ Hoàn tất!")
    print("=" * 60)
    print("\n💡 Tip: Chạy lại script này khi gặp lỗi download\n")
