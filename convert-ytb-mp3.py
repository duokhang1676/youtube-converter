import yt_dlp
import os

def download_youtube(url, format_type='mp3', quality=None, output_path='downloads'):
    """
    Download YouTube video as MP3 or MP4
    
    Args:
        url (str): YouTube video URL
        format_type (str): 'mp3' for audio only, 'mp4' for video
        quality (str): Quality setting (for mp3: '128', '192', '320'; for mp4: '360p', '480p', '720p', '1080p', 'best')
        output_path (str): Directory to save the file
    """
    # Set default quality based on format
    if quality is None:
        quality = '320' if format_type == 'mp3' else 'best'
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    # Configure yt-dlp options based on format
    if format_type == 'mp3':
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': quality,
            }],
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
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
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-us,en;q=0.5',
                'Sec-Fetch-Mode': 'navigate',
            },
            'age_limit': None,
            'geo_bypass': True,
            'nocheckcertificate': True,
        }
        format_name = f"MP3 (Audio {quality}kbps)"
        
    elif format_type == 'mp4':
        # Configure format based on quality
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
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-us,en;q=0.5',
                'Sec-Fetch-Mode': 'navigate',
            },
            'age_limit': None,
            'geo_bypass': True,
            'nocheckcertificate': True,
            'merge_output_format': 'mp4',
        }
        format_name = f"MP4 (Video {quality})"
    else:
        print(f"✗ Định dạng không hợp lệ: {format_type}")
        return False
    
    try:
        print(f"\nĐang tải xuống {format_name}: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'Unknown')
            print(f"\n✓ Tải xuống thành công: {title}")
            print(f"Định dạng: {format_name}")
            print(f"Đã lưu vào: {output_path}")
            
    except Exception as e:
        print(f"\n✗ Lỗi: {str(e)}")
        return False
    
    return True

def main():
    """Main function to run the converter"""
    print("=" * 60)
    print("CHƯƠNG TRÌNH TẢI YOUTUBE SANG MP3/MP4")
    print("=" * 60)
    
    while True:
        print("\n" + "=" * 60)
        print("Chọn định dạng:")
        print("  1. MP3 (Chỉ âm thanh)")
        print("  2. MP4 (Video)")
        print("  q. Thoát")
        print("=" * 60)
        
        choice = input("Nhập lựa chọn (1/2/q): ").strip()
        
        if choice.lower() == 'q':
            print("Tạm biệt!")
            break
        
        if choice == '1':
            format_type = 'mp3'
        elif choice == '2':
            format_type = 'mp4'
        else:
            print("✗ Lựa chọn không hợp lệ!")
            continue
        
        print("\nNhập link YouTube (hoặc 'b' để quay lại):")
        url = input("> ").strip()
        
        if url.lower() == 'b':
            continue
        
        if not url:
            print("✗ Vui lòng nhập link YouTube!")
            continue
        
        # Download with selected format
        download_youtube(url, format_type)
        
        print("\n" + "-" * 60)

if __name__ == "__main__":
    main()
