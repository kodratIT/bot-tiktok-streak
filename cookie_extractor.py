"""
Cookie Extractor untuk TikTok
Jalankan script ini di komputer lokal setelah login ke TikTok di browser.
"""
import json
import os
import sys

def extract_cookies_chrome():
    """Ekstrak cookies TikTok dari Chrome browser."""
    try:
        import browser_cookie3
        
        print("🔍 Mengambil cookies dari Chrome...")
        cookies = browser_cookie3.chrome(domain_name=".tiktok.com")
        
        cookie_list = []
        for cookie in cookies:
            cookie_list.append({
                "name": cookie.name,
                "value": cookie.value,
                "domain": cookie.domain,
                "path": cookie.path,
                "secure": cookie.secure,
                "httpOnly": getattr(cookie, 'httponly', False),
                "expires": cookie.expires
            })
        
        return cookie_list
    except Exception as e:
        print(f"❌ Error mengambil cookies dari Chrome: {e}")
        return None

def extract_cookies_firefox():
    """Ekstrak cookies TikTok dari Firefox browser."""
    try:
        import browser_cookie3
        
        print("🔍 Mengambil cookies dari Firefox...")
        cookies = browser_cookie3.firefox(domain_name=".tiktok.com")
        
        cookie_list = []
        for cookie in cookies:
            cookie_list.append({
                "name": cookie.name,
                "value": cookie.value,
                "domain": cookie.domain,
                "path": cookie.path,
                "secure": cookie.secure,
                "httpOnly": getattr(cookie, 'httponly', False),
                "expires": cookie.expires
            })
        
        return cookie_list
    except Exception as e:
        print(f"❌ Error mengambil cookies dari Firefox: {e}")
        return None

def extract_from_json_file(file_path: str):
    """
    Ekstrak cookies dari file JSON yang di-export manual.
    
    Cara export manual:
    1. Buka TikTok di browser
    2. Buka Developer Tools (F12)
    3. Ke tab Application > Cookies
    4. Export atau copy cookies
    """
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error membaca file {file_path}: {e}")
        return None

def save_cookies(cookies: list, output_file: str = "cookies.json"):
    """Simpan cookies ke file JSON."""
    with open(output_file, 'w') as f:
        json.dump(cookies, f, indent=2)
    print(f"✅ Cookies berhasil disimpan ke {output_file}")
    print(f"📊 Total {len(cookies)} cookies tersimpan")

def generate_env_string(cookies: list) -> str:
    """Generate string untuk environment variable."""
    return json.dumps(cookies)

def main():
    print("=" * 50)
    print("🍪 TikTok Cookie Extractor")
    print("=" * 50)
    print()
    print("Pilih metode ekstraksi cookies:")
    print("1. Chrome browser (otomatis)")
    print("2. Firefox browser (otomatis)")
    print("3. Dari file JSON (manual export)")
    print("4. Input cookies manual (paste dari DevTools)")
    print()
    
    choice = input("Pilih (1/2/3/4): ").strip()
    
    cookies = None
    
    if choice == "1":
        cookies = extract_cookies_chrome()
    elif choice == "2":
        cookies = extract_cookies_firefox()
    elif choice == "3":
        file_path = input("Masukkan path file JSON: ").strip()
        cookies = extract_from_json_file(file_path)
    elif choice == "4":
        print("\n📝 Cara mendapatkan cookies manual:")
        print("1. Buka TikTok di browser dan login")
        print("2. Buka Developer Tools (F12)")
        print("3. Ke tab Network")
        print("4. Refresh halaman")
        print("5. Klik request apapun ke tiktok.com")
        print("6. Lihat 'Request Headers' > 'Cookie'")
        print("7. Copy seluruh value cookie")
        print()
        
        cookie_string = input("Paste cookie string: ").strip()
        
        # Parse cookie string format: name1=value1; name2=value2
        cookies = []
        for item in cookie_string.split(";"):
            item = item.strip()
            if "=" in item:
                name, value = item.split("=", 1)
                cookies.append({
                    "name": name.strip(),
                    "value": value.strip(),
                    "domain": ".tiktok.com",
                    "path": "/",
                    "secure": True,
                    "httpOnly": False
                })
    else:
        print("❌ Pilihan tidak valid")
        sys.exit(1)
    
    if not cookies:
        print("❌ Gagal mengambil cookies")
        sys.exit(1)
    
    # Simpan ke file
    save_cookies(cookies)
    
    # Generate env string
    env_string = generate_env_string(cookies)
    
    print()
    print("=" * 50)
    print("🔐 ENVIRONMENT VARIABLE untuk Cloud Function:")
    print("=" * 50)
    print()
    print("TIKTOK_COOKIES=" + env_string[:100] + "..." if len(env_string) > 100 else "TIKTOK_COOKIES=" + env_string)
    print()
    print("💡 Untuk melihat full value, buka file cookies.json")
    print()
    
    # Tampilkan cookies penting
    important_cookies = ["sessionid", "sid_tt", "uid_tt", "sid_guard", "tt_csrf_token"]
    print("🔑 Cookies penting yang ditemukan:")
    for cookie in cookies:
        if cookie["name"] in important_cookies:
            print(f"  ✓ {cookie['name']}")

if __name__ == "__main__":
    main()
