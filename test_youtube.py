#!/usr/bin/env python3
"""
Test YouTube download với các player clients khác nhau
"""
import yt_dlp

def test_clients(url):
    """Test different player clients to find working one"""
    
    print("\n" + "="*70)
    print("🧪 TESTING YOUTUBE DOWNLOAD WITH DIFFERENT CLIENTS")
    print("="*70 + "\n")
    
    clients = [
        {
            'name': 'android_creator',
            'ua': 'com.google.android.youtube/19.09.37 (Linux; U; Android 11) gzip',
            'desc': 'YouTube Creator Studio (Best - Recommended)'
        },
        {
            'name': 'ios',
            'ua': 'com.google.ios.youtube/19.09.4 (iPhone14,3; U; CPU iOS 15_6 like Mac OS X)',
            'desc': 'iOS YouTube App'
        },
        {
            'name': 'android',
            'ua': 'com.google.android.youtube/17.31.35 (Linux; U; Android 11) gzip',
            'desc': 'Android YouTube App'
        },
        {
            'name': 'mweb',
            'ua': 'Mozilla/5.0 (Linux; Android 11) AppleWebKit/537.36 Mobile Safari/537.36',
            'desc': 'Mobile Web'
        },
        {
            'name': 'web',
            'ua': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122.0.0.0',
            'desc': 'Desktop Web Browser'
        },
    ]
    
    working_clients = []
    
    for idx, client_info in enumerate(clients, 1):
        client = client_info['name']
        ua = client_info['ua']
        desc = client_info['desc']
        
        print(f"\n[{idx}/{len(clients)}] Testing: {client}")
        print(f"Description: {desc}")
        print("-" * 70)
        
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
            'extractor_args': {
                'youtube': {
                    'player_client': [client],
                    'player_skip': ['webpage', 'configs', 'js'],
                }
            },
            'http_headers': {
                'User-Agent': ua,
            },
            'socket_timeout': 30,
        }
        
        try:
            print("⏳ Extracting info...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                duration = info.get('duration', 0)
                uploader = info.get('uploader', 'Unknown')
                
                print(f"✅ SUCCESS!")
                print(f"   Title: {title}")
                print(f"   Uploader: {uploader}")
                print(f"   Duration: {duration}s ({duration//60}m {duration%60}s)")
                
                working_clients.append({
                    'client': client,
                    'name': desc,
                    'title': title
                })
                
        except Exception as e:
            error_msg = str(e)
            if 'bot' in error_msg.lower():
                print(f"❌ FAILED: Bot detection triggered")
            elif 'available' in error_msg.lower():
                print(f"❌ FAILED: Video not available with this client")
            elif 'timeout' in error_msg.lower():
                print(f"⚠️  TIMEOUT: Request took too long")
            else:
                print(f"❌ FAILED: {error_msg[:100]}")
    
    # Summary
    print("\n" + "="*70)
    print("📊 TEST RESULTS SUMMARY")
    print("="*70)
    
    if working_clients:
        print(f"\n✅ {len(working_clients)}/{len(clients)} clients worked!\n")
        print("Working clients (in order of recommendation):")
        for i, wc in enumerate(working_clients, 1):
            print(f"  {i}. {wc['client']:20s} - {wc['name']}")
        
        print(f"\n🎯 RECOMMENDED: Use '{working_clients[0]['client']}' in your config")
        print(f"   Video detected: {working_clients[0]['title']}")
        
        return working_clients[0]['client']
    else:
        print("\n❌ No working clients found!")
        print("\nPossible reasons:")
        print("  • Video is private or deleted")
        print("  • Video has region restrictions")
        print("  • Your IP is temporarily blocked by YouTube")
        print("  • Video requires sign-in (age-restricted)")
        print("\nSuggestions:")
        print("  1. Try a different video (public, popular)")
        print("  2. Wait 10-30 minutes (rate limit cooldown)")
        print("  3. Update yt-dlp: pip install -U yt-dlp")
        print("  4. Check if video loads in browser")
        
        return None

def test_download(url, client='android_creator'):
    """Test actual download with best client"""
    
    print("\n" + "="*70)
    print(f"🎬 TESTING ACTUAL DOWNLOAD WITH CLIENT: {client}")
    print("="*70 + "\n")
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
        'skip_download': True,  # Don't actually download, just test
        'extractor_args': {
            'youtube': {
                'player_client': [client, 'android', 'ios'],
                'player_skip': ['webpage', 'configs', 'js'],
            }
        },
        'http_headers': {
            'User-Agent': 'com.google.android.youtube/19.09.37 (Linux; U; Android 11) gzip',
        },
    }
    
    try:
        print("⏳ Extracting full video info...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            print(f"\n✅ DOWNLOAD TEST SUCCESSFUL!")
            print(f"\nVideo Info:")
            print(f"  Title: {info.get('title')}")
            print(f"  Duration: {info.get('duration')}s")
            print(f"  Uploader: {info.get('uploader')}")
            print(f"  Views: {info.get('view_count'):,}")
            print(f"  Upload date: {info.get('upload_date')}")
            
            # Check formats
            formats = info.get('formats', [])
            print(f"\n  Available formats: {len(formats)}")
            
            # Find best audio
            audio_formats = [f for f in formats if f.get('acodec') != 'none' and f.get('vcodec') == 'none']
            if audio_formats:
                best_audio = max(audio_formats, key=lambda x: x.get('abr', 0) or 0)
                print(f"  Best audio quality: {best_audio.get('abr')}kbps {best_audio.get('acodec')}")
            
            print(f"\n🎉 This video CAN be downloaded successfully!")
            return True
            
    except Exception as e:
        print(f"\n❌ DOWNLOAD TEST FAILED!")
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════════════╗
    ║           🔬 YOUTUBE DOWNLOAD CLIENT TESTER                        ║
    ║                                                                    ║
    ║  This script tests which player client works best for YouTube     ║
    ║  downloads on your current network/IP.                            ║
    ╚════════════════════════════════════════════════════════════════════╝
    """)
    
    # Get URL from user
    test_url = input("📺 Enter YouTube URL to test: ").strip()
    
    if not test_url:
        print("❌ No URL provided. Exiting.")
        exit(1)
    
    # Validate URL
    if 'youtube.com' not in test_url and 'youtu.be' not in test_url:
        print("⚠️  Warning: URL doesn't look like a YouTube link")
        confirm = input("Continue anyway? (y/n): ").strip().lower()
        if confirm != 'y':
            exit(1)
    
    # Test clients
    best_client = test_clients(test_url)
    
    # If found working client, test download
    if best_client:
        print("\n")
        test_dl = input(f"🧪 Test actual download with '{best_client}'? (y/n): ").strip().lower()
        if test_dl == 'y':
            test_download(test_url, best_client)
    
    print("\n" + "="*70)
    print("✨ TEST COMPLETED!")
    print("="*70)
    print("\nNext steps:")
    print("  1. Update your code to use the working client")
    print("  2. Git commit and push changes")
    print("  3. Redeploy on Render (clear cache)")
    print("  4. Test on production\n")
