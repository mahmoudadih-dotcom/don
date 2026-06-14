import yt_dlp

def download_any_video():
    url = input("حط رابط فيديو بنترست أو أي منصة هون: ")
    
    ydl_opts = {
        'format': 'best',
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': False,
        'no_warnings': True,
        # هاد السطر عشان يحل مشاكل الروابط غير المدعومة أحياناً
        'ignoreerrors': True, 
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("⏳ جاري فحص الرابط والبدء بالتحميل...")
            ydl.download([url])
            print("✅ خلصنا! المفروض الفيديو صار عندك هسا.")
    except Exception as e:
        print(f"❌ لسه في مشكلة: {e}")

download_any_video()