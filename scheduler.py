"""
TikTok DM Scheduler
Jalankan dengan: python scheduler.py
"""
import schedule
import time
import sys
from datetime import datetime
import pytz

# Set timezone WIB
WIB = pytz.timezone('Asia/Jakarta')

def get_wib_time():
    """Get current time in WIB."""
    return datetime.now(WIB)

def send_dm_job():
    """Job untuk kirim DM."""
    print(f"\n{'='*50}", flush=True)
    print(f"⏰ [{get_wib_time().strftime('%Y-%m-%d %H:%M:%S')} WIB] Running scheduled DM...", flush=True)
    print(f"{'='*50}", flush=True)
    
    try:
        # Import di sini untuk menghindari circular import
        from browser_automation import send_dm_sync, load_cookies_from_file
        import config
        
        print(f"📍 Target: @{config.TARGET_USERNAME}", flush=True)
        print(f"📝 Message: {config.DM_MESSAGE}", flush=True)
        
        cookies = load_cookies_from_file(config.COOKIES_FILE)
        print(f"🍪 Loaded {len(cookies)} cookies", flush=True)
        
        result = send_dm_sync(
            cookies,
            config.TARGET_USERNAME,
            config.DM_MESSAGE,
            headless=True
        )
        print(f"📋 Result: {result}", flush=True)
        
    except Exception as e:
        print(f"❌ Error: {e}", flush=True)
        import traceback
        traceback.print_exc()


def main():
    # Disable buffering
    sys.stdout.reconfigure(line_buffering=True)
    
    print("="*50, flush=True)
    print("🤖 TikTok DM Scheduler Started", flush=True)
    print("="*50, flush=True)
    
    try:
        import config
        print(f"📍 Target: @{config.TARGET_USERNAME}", flush=True)
        print(f"📝 Message: {config.DM_MESSAGE}", flush=True)
    except Exception as e:
        print(f"❌ Config error: {e}", flush=True)
    
    now = get_wib_time()
    print(f"⏰ Current time: {now.strftime('%Y-%m-%d %H:%M:%S')} WIB", flush=True)
    print(f"📍 Server timezone: CST (UTC+8), WIB is UTC+7", flush=True)
    print(f"   Server ahead by 1 hour", flush=True)
    print(flush=True)
    
    # PENTING: schedule library pakai waktu server (CST)
    # CST = WIB + 1 jam
    # Jadi 21:58 WIB = 22:58 CST
    #      07:00 WIB = 08:00 CST
    
    # Jadwal jam 21:58 WIB hari ini = 22:58 CST
    print("📅 Scheduled: 21:58 WIB (22:58 server time) HARI INI", flush=True)
    schedule.every().day.at("22:58").do(send_dm_job)
    
    # Jadwal jam 7 pagi WIB setiap hari = 08:00 CST
    print("📅 Scheduled: 07:00 WIB (08:00 server time) SETIAP HARI", flush=True)
    schedule.every().day.at("08:00").do(send_dm_job)
    
    print(flush=True)
    print("⏳ Waiting for scheduled jobs...", flush=True)
    print("   Next run will be shown below", flush=True)
    print("="*50, flush=True)
    
    # Main loop
    while True:
        try:
            schedule.run_pending()
            # Print heartbeat setiap 5 menit
            if int(time.time()) % 300 == 0:
                print(f"💓 Heartbeat: {get_wib_time().strftime('%H:%M:%S')} WIB - Scheduler running", flush=True)
            time.sleep(30)
        except Exception as e:
            print(f"❌ Loop error: {e}", flush=True)
            time.sleep(60)


if __name__ == "__main__":
    main()
